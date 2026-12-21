# concatination the strings

# Take first and last name as input
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

# Method 1: Using the + operator (remember to add a space)
# full_name = first_name + " " + last_name

# Method 2: Using an f-string (cleaner and recommended)
full_name = f"{first_name} {last_name}"

# Print the result
print("Full Name:", full_name)