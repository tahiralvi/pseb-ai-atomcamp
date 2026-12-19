# Q1: Receipt program

customer_name = input("Enter customer name: ").strip()
quantity = int(input("Enter quantity: "))
unit_price = float(input("Enter unit price: "))

total = quantity * unit_price

print(f"{customer_name} bought {quantity} items. Total: Rs {total:.1f}")

# --- Invalid identifiers check ---
# Names given: 2nd_price, totals, _discount, class
#
# Invalid:
# 1. 2nd_price -> Invalid because variable names cannot start with a digit.
# 2. class -> Invalid because 'class' is a reserved keyword in Python.
#
# Valid:
# - totals -> Valid identifier.
# - _discount -> Valid identifier (starting with an underscore is allowed).