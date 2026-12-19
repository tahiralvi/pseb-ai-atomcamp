# Q5: Dictionaries and sets

week1 = ["Ali", "Sara", "Ali", "Zara"]
week2 = ["Sara", "Usman", "Zara"]
sales = {"Green Tea": 34, "Rusk Pack": 12, "Dates Box": 21}

# Convert lists to sets (this also removes duplicates like "Ali")
set_week1 = set(week1)
set_week2 = set(week2)

# (a) Customers in both weeks and new customers in week 2
both_weeks = set_week1 & set_week2
new_in_week2 = set_week2 - set_week1

print("Customers in both weeks:", both_weeks)
print("New customers in week 2:", new_in_week2)

# (b) Print sales for "Biscuits" without causing an error
print("Biscuits sales:", sales.get("Biscuits", 0))

# (c) Dictionary comprehension for products with 20 or more sales
top_sales = {product: count for product, count in sales.items() if count >= 20}
print("Products with 20+ sales:", top_sales)