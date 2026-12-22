from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Shop Sales Dashboard",
    page_icon=":shopping_trolley:",
    layout="wide",
)


@st.cache_data
def load_data(csv_path: Path) -> pd.DataFrame:
    data = pd.read_csv(csv_path)
    data["order_date"] = pd.to_datetime(data["order_date"], errors="coerce")
    data["month"] = data["order_date"].dt.strftime("%Y-%m")
    data["total"] = pd.to_numeric(data["total"], errors="coerce")
    data["rating"] = pd.to_numeric(data["rating"], errors="coerce")
    data["delivery_days"] = pd.to_numeric(
        data["delivery_days"], errors="coerce"
    )
    return data


data_path = Path(__file__).resolve().parent / "data" / "clean" / "orders_clean.csv"

if not data_path.exists():
    st.error(
        f"Clean data not found at `{data_path}`. "
        "Run `pipeline.py` first to generate the dashboard data."
    )
    st.stop()

data = load_data(data_path)

st.title("Shop Sales Dashboard")
st.caption("Explore sales performance, delivery, and customer ratings.")

valid_dates = data["order_date"].dropna()
minimum_date = valid_dates.min().date()
maximum_date = valid_dates.max().date()

st.sidebar.header("Filters")
cities = sorted(data["city"].dropna().unique())
categories = sorted(data["category"].dropna().unique())

chosen_cities = st.sidebar.multiselect("City", cities, default=cities)
chosen_categories = st.sidebar.multiselect(
    "Category", categories, default=categories
)
chosen_dates = st.sidebar.date_input(
    "Order date",
    value=(minimum_date, maximum_date),
    min_value=minimum_date,
    max_value=maximum_date,
)

if len(chosen_dates) != 2:
    st.info("Select both a start and end date.")
    st.stop()

start_date, end_date = chosen_dates

view = data[
    data["city"].isin(chosen_cities)
    & data["category"].isin(chosen_categories)
    & data["order_date"].dt.date.between(start_date, end_date)
].copy()

if view.empty:
    st.warning("No orders match the selected filters.")
    st.stop()

total_sales = view["total"].sum()
average_order_value = view["total"].mean()
average_rating = view["rating"].mean()
average_delivery = view["delivery_days"].mean()

a, b, c, d = st.columns(4)
a.metric("Total sales", f"Rs {total_sales:,.0f}")
b.metric("Orders", f"{len(view):,}")
c.metric("Average rating", f"{average_rating:.2f}" if pd.notna(average_rating) else "-")
d.metric(
    "Avg. delivery",
    f"{average_delivery:.1f} days" if pd.notna(average_delivery) else "-",
)

left, right = st.columns(2)

with left:
    st.subheader("Sales by category")
    sales_by_category = (
        view.groupby("category", as_index=False)["total"]
        .sum()
        .sort_values("total", ascending=False)
    )
    st.bar_chart(
        sales_by_category.set_index("category"),
        x_label="Category",
        y_label="Sales (Rs)",
    )

with right:
    st.subheader("Sales per month")
    sales_by_month = (
        view.dropna(subset=["month"])
        .groupby("month", as_index=False)["total"]
        .sum()
        .sort_values("month")
    )
    if sales_by_month.empty:
        st.info("No monthly sales data is available.")
    else:
        st.line_chart(
            sales_by_month.set_index("month"),
            x_label="Month",
            y_label="Sales (Rs)",
        )

left, right = st.columns(2)

with left:
    st.subheader("Delivery days and rating")
    scatter_data = view.dropna(subset=["delivery_days", "rating"])
    if scatter_data.empty:
        st.info("No delivery or rating data is available.")
    else:
        st.scatter_chart(
            scatter_data,
            x="delivery_days",
            y="rating",
            color="category",
            size="total",
        )

with right:
    st.subheader("Filter summary")
    st.write(
        {
            "Cities": len(chosen_cities),
            "Categories": len(chosen_categories),
            "Date range": f"{start_date} to {end_date}",
            "Average order value": f"Rs {average_order_value:,.0f}",
        }
    )

st.subheader("Orders")
display_columns = [
    "order_id",
    "order_date",
    "city",
    "category",
    "qty",
    "price",
    "total",
    "delivery_days",
    "rating",
]
st.dataframe(
    view[display_columns].sort_values("order_date", ascending=False),
    hide_index=True,
    use_container_width=True,
    column_config={
        "order_date": st.column_config.DateColumn("Order date", format="DD MMM YYYY"),
        "price": st.column_config.NumberColumn("Price (Rs)", format="Rs %.0f"),
        "total": st.column_config.NumberColumn("Total (Rs)", format="Rs %.0f"),
        "delivery_days": st.column_config.NumberColumn("Delivery (days)", format="%d"),
        "rating": st.column_config.NumberColumn("Rating", format="%.1f"),
    },
)

csv_download = view[display_columns].to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered orders",
    data=csv_download,
    file_name="filtered_orders.csv",
    mime="text/csv",
)
