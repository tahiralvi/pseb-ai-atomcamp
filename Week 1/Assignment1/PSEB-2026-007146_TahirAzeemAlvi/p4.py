# Q4: Lists and tuples

inventory = [
    ("Green Tea", 450, 12),
    ("Rusk Pack", 180, 3),
    ("Honey Jar", 1250, 0),
]

# (a) List comprehension for products with stock below 5
low_stock = [item for item in inventory if item[2] < 5]
print("Low stock products:", low_stock)

# (b) Sort products by price, highest to lowest
sorted_by_price = sorted(inventory, key=lambda item: item[1], reverse=True)
print("Sorted by price (high to low):", sorted_by_price)

# (c) Why inventory[1][2] = 20 gives an error:
# inventory[1] is a tuple ("Rusk Pack", 180, 3).
# Tuples in Python are immutable, meaning their elements cannot be changed
# directly after creation. Trying to assign to index [2] raises a TypeError.

# Correct way to update Rusk Pack's stock: replace the tuple with a new one
name, price, _ = inventory[1]
inventory[1] = (name, price, 20)

print("Updated inventory:", inventory)