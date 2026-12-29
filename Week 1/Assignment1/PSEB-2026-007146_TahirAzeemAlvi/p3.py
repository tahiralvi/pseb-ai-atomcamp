# Q3: Operators

customer_type = input("Enter customer type (gold/regular): ").strip().lower()
bill = float(input("Enter total bill amount: "))
quantity = int(input("Enter number of items to pack: "))

# Ternary operator for 10% discount if gold customer OR bill >= 5000
discount = bill * 0.10 if (customer_type == "gold" or bill >= 5000) else 0
final_bill = bill - discount

print(f"Discount: Rs {discount:.2f}")
print(f"Final bill: Rs {final_bill:.2f}")

# Packing items 6 to a box
full_boxes = quantity // 6
leftover = quantity % 6

print(f"Full boxes: {full_boxes}")
print(f"Leftover items: {leftover}")

# --- Predictions & Explanations ---
# Prediction 1: print(5 < 6 < 6)
# I predict this will print False.
# Explanation: Python chains comparisons, so this means (5 < 6) and (6 < 6).
# 5 < 6 is True, but 6 < 6 is False, so the combined result is False.

# Prediction 2: print(10 and 0 or "done")
# I predict this will print done.
# Explanation: 'and' has higher precedence than 'or'.
# First, (10 and 0) evaluates to 0 because 0 is falsy.
# Then, (0 or "done") evaluates to "done" because 0 is falsy.

# Running them to verify:
print(5 < 6 < 6)
print(10 and 0 or "done")