import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "clean"
CHART_DIR = BASE_DIR / "charts"
DATABASE_PATH = BASE_DIR / "data" / "shop.db"


def read_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Required input file not found: {path}")
    return pd.read_csv(path)


def clean_category(category: pd.Series) -> pd.Series:
    cleaned = (
        category.fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.title()
        .replace({"Electronic": "Electronics", "Clothes": "Clothing"})
    )
    return cleaned


def clean_orders(orders: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, int]:
    raw_count = len(orders)
    orders = orders.drop_duplicates().copy()
    duplicates_removed = raw_count - len(orders)

    orders["category"] = clean_category(orders["category"])
    orders["price"] = pd.to_numeric(
        orders["price"]
        .astype(str)
        .str.replace(r"(?i)rs\.?\s*", "", regex=True)
        .str.replace(",", "", regex=False)
        .str.strip(),
        errors="coerce",
    )

    for column in ("qty", "delivery_days", "rating"):
        orders[column] = pd.to_numeric(orders[column], errors="coerce")

    orders["order_date"] = pd.to_datetime(
        orders["order_date"], errors="coerce"
    )

    reasons = pd.Series("", index=orders.index, dtype="object")
    reasons.loc[orders["qty"].isna()] = "Quantity is missing"
    reasons.loc[
        (orders["qty"] < 1) & (reasons == "")
    ] = "Quantity is below 1"
    reasons.loc[
        orders["price"].isna() & (reasons == "")
    ] = "Price is missing or invalid"
    reasons.loc[
        (orders["price"] > 100000) & (reasons == "")
    ] = "Price is too high"
    reasons.loc[
        orders["order_date"].isna() & (reasons == "")
    ] = "Date does not exist"

    rejected = orders.loc[reasons != ""].copy()
    rejected["reason"] = reasons.loc[reasons != ""]
    clean = orders.loc[reasons == ""].drop(columns=["reason"], errors="ignore").copy()

    clean["total"] = clean["qty"] * clean["price"]

    if raw_count - duplicates_removed - len(rejected) != len(clean):
        raise RuntimeError("Order validation did not preserve the expected row count")

    return clean, rejected, duplicates_removed


def clean_customers(customers: pd.DataFrame) -> pd.DataFrame:
    clean = customers.drop_duplicates().copy()
    clean["city"] = (
        clean["city"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.title()
    )
    clean["city"] = clean["city"].replace("", "Unknown")
    return clean


def save_database(
    customers: pd.DataFrame, orders: pd.DataFrame, database_path: Path
) -> pd.DataFrame:
    with sqlite3.connect(database_path) as connection:
        customers.to_sql(
            "customers", connection, if_exists="replace", index=False
        )
        orders.to_sql("orders", connection, if_exists="replace", index=False)

        joined = pd.read_sql_query(
            """
            SELECT
                orders.*,
                COALESCE(customers.city, 'Unknown') AS city
            FROM orders
            LEFT JOIN customers
                ON orders.customer_id = customers.customer_id
            """,
            connection,
        )

    joined["order_date"] = pd.to_datetime(
        joined["order_date"], errors="coerce"
    )
    joined["month"] = joined["order_date"].dt.strftime("%Y-%m")
    return joined


def save_chart(
    chart_path: Path,
    x,
    y,
    title: str,
    x_label: str,
    y_label: str,
    chart_type: str = "bar",
) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))

    if chart_type == "line":
        ax.plot(x, y, marker="o")
        ax.set_ylim(bottom=0)
    elif chart_type == "scatter":
        ax.scatter(x, y)
    else:
        ax.bar(x, y)

    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(chart_path, dpi=120)
    plt.close(fig)


def generate_reports(data: pd.DataFrame) -> None:
    by_category = (
        data.groupby("category", as_index=True)["total"]
        .sum()
        .sort_values(ascending=False)
    )
    save_chart(
        CHART_DIR / "1_category.png",
        by_category.index,
        by_category.values,
        "Sales By Category",
        "Category",
        "Sales (Rs)",
    )

    by_month = (
        data.groupby("month", as_index=True)["total"]
        .sum()
        .sort_index()
    )
    save_chart(
        CHART_DIR / "2_month.png",
        by_month.index,
        by_month.values,
        "Monthly Sales",
        "Month",
        "Sales (Rs)",
        chart_type="line",
    )

    save_chart(
        CHART_DIR / "3_rating.png",
        data["delivery_days"],
        data["rating"],
        "Delivery Days vs Customer Ratings",
        "Delivery Days",
        "Customer Rating",
        chart_type="scatter",
    )


def write_quality_report(
    raw_count: int,
    duplicates_removed: int,
    rejected: pd.DataFrame,
    clean_count: int,
) -> None:
    details = rejected[["order_id", "reason"]].to_string(index=False)
    report = (
        f"Raw Orders: {raw_count}\n"
        f"Duplicates Removed: {duplicates_removed}\n"
        f"Rejected Orders: {len(rejected)}\n"
        f"Clean Orders: {clean_count}\n\n"
        "Rejected Order Details:\n"
        f"{details}\n"
    )
    (BASE_DIR / "quality_report.txt").write_text(
        report, encoding="utf-8"
    )


def run_pipeline() -> pd.DataFrame:
    for directory in (RAW_DIR, CLEAN_DIR, CHART_DIR):
        directory.mkdir(parents=True, exist_ok=True)

    customers = read_csv(RAW_DIR / "customers.csv")
    raw_orders = read_csv(RAW_DIR / "orders.csv")

    orders, rejected, duplicates_removed = clean_orders(raw_orders)
    customers = clean_customers(customers)
    joined = save_database(customers, orders, DATABASE_PATH)

    joined.to_csv(CLEAN_DIR / "orders_clean.csv", index=False)
    rejected.to_csv(CLEAN_DIR / "rejected_orders.csv", index=False)

    generate_reports(joined)
    write_quality_report(
        raw_count=len(raw_orders),
        duplicates_removed=duplicates_removed,
        rejected=rejected,
        clean_count=len(orders),
    )

    print(f"Customers: {len(customers)}")
    print(f"Rejected Orders: {len(rejected)}")
    print(f"Clean Orders: {len(orders)}")
    print(f"Total Sales: {orders['total'].sum():,.2f}")
    print("Pipeline completed successfully")
    return joined


if __name__ == "__main__":
    run_pipeline()
