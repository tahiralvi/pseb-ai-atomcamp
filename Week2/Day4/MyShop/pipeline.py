
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================
# 1. CREATE REQUIRED FOLDERS
# ==========================================

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/clean", exist_ok=True)
os.makedirs("charts", exist_ok=True)

# ==========================================
# 2. READ CSV FILES
# ==========================================

customers = pd.read_csv("data/raw/customers.csv")
orders = pd.read_csv("data/raw/orders.csv")

print("Customers:", len(customers))
print("Orders:", len(orders))

print("\nFirst 3 Orders:")
print(orders[["order_id", "category", "qty", "price", "rating"]].head(3))

print("\nMissing Values:")
print(orders.isna().sum())

print("\nDuplicate Orders:", orders.duplicated().sum())


# ==========================================
# 3. REMOVE DUPLICATES
# ==========================================

raw_count = len(orders)

orders = orders.drop_duplicates()

copies = raw_count - len(orders)

print("\nAfter Removing Duplicates:", len(orders))


# ==========================================
# 4. CLEAN CATEGORY
# ==========================================

orders["category"] = (
    orders["category"]
    .fillna("Unknown")
    .astype(str)
    .str.strip()
    .str.title()
)

orders["category"] = orders["category"].replace({
    "Electronic": "Electronics",
    "Clothes": "Clothing"
})

print("\nCategories:")
print(orders["category"].unique())


# ==========================================
# 5. CLEAN PRICE
# ==========================================

orders["price"] = (
    orders["price"]
    .astype(str)
    .str.replace(r"(?i)rs\.?\s*", "", regex=True)
    .str.replace(",", "", regex=False)
    .str.strip()
)

orders["price"] = pd.to_numeric(
    orders["price"], errors="coerce"
)

print("\nClean Prices:")
print(orders["price"].head(3))


# ==========================================
# 6. CLEAN NUMERIC COLUMNS
# ==========================================

for col in ["qty", "delivery_days", "rating"]:
    orders[col] = pd.to_numeric(
        orders[col], errors="coerce"
    )


# ==========================================
# 7. CLEAN ORDER DATE
# ==========================================

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

print("\nInvalid Dates:",
      orders["order_date"].isna().sum())


# ==========================================
# 8. VALIDATE ORDERS
# ==========================================

orders["reason"] = ""

# Missing quantity
orders.loc[
    orders["qty"].isna(),
    "reason"
] = "Quantity is missing"

# Quantity below 1
orders.loc[
    (orders["qty"] < 1) & (orders["reason"] == ""),
    "reason"
] = "Quantity is below 1"

# Missing price
orders.loc[
    orders["price"].isna() & (orders["reason"] == ""),
    "reason"
] = "Price is missing or invalid"

# Price too high
orders.loc[
    (orders["price"] > 100000) & (orders["reason"] == ""),
    "reason"
] = "Price is too high"

# Invalid date
orders.loc[
    orders["order_date"].isna() & (orders["reason"] == ""),
    "reason"
] = "Date does not exist"


# Separate rejected and clean orders

rejected = orders[orders["reason"] != ""].copy()

orders = orders[
    orders["reason"] == ""
].drop(columns="reason").copy()

print("\nRejected Orders:")
print(rejected[["order_id", "reason"]])

print("\nClean Orders:", len(orders))


# ==========================================
# 9. DATA QUALITY CHECK
# ==========================================

print("\nData Quality Calculation:")

print(
    raw_count,
    "-",
    copies,
    "-",
    len(rejected),
    "=",
    len(orders)
)

assert raw_count - copies - len(rejected) == len(orders)


# ==========================================
# 10. CLEAN CUSTOMERS
# ==========================================

customers = customers.drop_duplicates().copy()

customers["city"] = (
    customers["city"]
    .fillna("Unknown")
    .astype(str)
    .str.strip()
    .str.title()
)

print("\nTotal Customers:", len(customers))

print("\nCities:")
print(customers["city"].unique())


# ==========================================
# 11. CALCULATE TOTAL SALES
# ==========================================

orders["total"] = orders["qty"] * orders["price"]

print("\nTotal Sales:", orders["total"].sum())


# ==========================================
# 12. SAVE DATA INTO SQLITE DATABASE
# ==========================================

con = sqlite3.connect("data/shop.db")

customers.to_sql(
    "customers",
    con,
    if_exists="replace",
    index=False
)

orders.to_sql(
    "orders",
    con,
    if_exists="replace",
    index=False
)

print("\nData Saved in SQLite Database")


# ==========================================
# 13. JOIN CUSTOMERS AND ORDERS
# ==========================================

query = """
SELECT
    orders.*,
    COALESCE(customers.city, 'Unknown') AS city
FROM orders
LEFT JOIN customers
ON orders.customer_id = customers.customer_id
"""

data = pd.read_sql_query(query, con)

con.close()

# Convert date back to datetime after SQL reading
data["order_date"] = pd.to_datetime(
    data["order_date"],
    errors="coerce"
)

print("\nRows After Join:", len(data))


# ==========================================
# 14. SAVE CLEANED CSV FILES
# ==========================================

data.to_csv(
    "data/clean/orders_clean.csv",
    index=False
)

rejected.to_csv(
    "data/clean/rejected_orders.csv",
    index=False
)

print("\nCleaned CSV Files Saved Successfully")


# ==========================================
# 15. SALES BY CATEGORY
# ==========================================

by_category = (
    data.groupby("category")["total"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales By Category:")
print(by_category)

plt.figure(figsize=(9, 5))

plt.bar(by_category.index, by_category.values)

plt.title("Sales By Category")
plt.xlabel("Category")
plt.ylabel("Sales (Rs)")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("charts/1_category.png")

plt.show()


# ==========================================
# 16. MONTHLY SALES ANALYSIS
# ==========================================

data["month"] = data["order_date"].dt.strftime("%Y-%m")

by_month = (
    data.groupby("month")["total"]
    .sum()
    .sort_index()
)

print("\nMonthly Sales:")
print(by_month)

plt.figure(figsize=(10, 5))

plt.plot(
    by_month.index,
    by_month.values,
    marker="o"
)

plt.ylim(bottom=0)

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales (Rs)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/2_month.png")

plt.show()


# ==========================================
# 17. DELIVERY DAYS VS CUSTOMER RATINGS
# ==========================================

fast = data.loc[
    data["delivery_days"] <= 2,
    "rating"
].mean()

slow = data.loc[
    data["delivery_days"] >= 5,
    "rating"
].mean()

print("\nAverage Customer Ratings:")

print("Fast Delivery:", round(fast, 2))
print("Slow Delivery:", round(slow, 2))


plt.figure(figsize=(8, 5))

plt.scatter(
    data["delivery_days"],
    data["rating"]
)

plt.title("Delivery Days vs Customer Ratings")

plt.xlabel("Delivery Days")
plt.ylabel("Customer Rating")

plt.tight_layout()

plt.savefig("charts/3_rating.png")

plt.show()


# ==========================================
# 18. CITY-WISE DELIVERY ANALYSIS
# ==========================================

print("\nMedian Delivery Days By City:")

print(
    data.groupby("city")["delivery_days"]
    .median()
    .sort_values()
)


# ==========================================
# 19. GENERATE QUALITY REPORT
# ==========================================

with open("quality_report.txt", "w") as report:

    report.write(f"Raw Orders: {raw_count}\n")

    report.write(f"Duplicates Removed: {copies}\n")

    report.write(f"Rejected Orders: {len(rejected)}\n")

    report.write(f"Clean Orders: {len(orders)}\n\n")

    report.write("Rejected Order Details:\n")

    report.write(
        rejected[["order_id", "reason"]]
        .to_string(index=False)
    )

print("\nQuality Report Saved Successfully")

print("\n================================")
print("PROJECT COMPLETED SUCCESSFULLY")
print("================================")
