# Q7: Functions and debugging

# (a) calculate_bill function
def calculate_bill(*items, discount=0):
    subtotal = 0
    for name, price, qty in items:
        subtotal += price * qty

    discount_amount = subtotal * (discount / 100)
    return subtotal - discount_amount


# Test call from the assignment
total = calculate_bill(("Tea", 450, 2), ("Rusk", 180, 3), discount=10)
print(f"Total bill after discount: Rs {total:.2f}")


# (b) Recursive digit_sum function
def digit_sum(n):
    n = abs(n)
    if n < 10:
        return n
    return (n % 10) + digit_sum(n // 10)


print("Digit sum of 2025:", digit_sum(2025))


# (c) Debugging the given snippet
#
# Errors in the original code:
# 1. SyntaxError: Missing colon ':' at the end of 'def total_price(price, qty)'
# 2. TypeError: Cannot concatenate a string ("Total: ") with an integer returned by total_price().
#    Fix by converting to str() or using an f-string.
# 3. KeyError: "honey" does not exist in the stock dictionary (only "tea" does).

def total_price(price, qty):
    return price * qty


stock = {"tea": 450}

try:
    print(f"Total: {total_price(450, 2)}")
    print(stock["honey"])
except TypeError as e:
    print(f"Type error occurred: {e}")
except KeyError as e:
    print(f"Key error: {e} is not in stock.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")