# Q2: Strings

raw = " Tahir Alvi | 0300-1234567 | ORD#2026-0042"

# Split the string into three parts using the pipe character
parts = raw.split("|")

# 1. Clean and format the name
name = parts[0].strip().title()

# 2. Clean the phone number and remove the hyphen
phone = parts[1].strip().replace("-", "")

# 3. Clean the order part and slice out the year (2025)
order_part = parts[2].strip()
year = order_part[4:8]

print(name)
print(phone)
print(year)

# --- Predictions & Explanations ---
# Prediction 1: print(True + True * 3)
# I predict this will print 4.
# Explanation: In Python, True behaves like 1 in arithmetic. Due to operator
# precedence, multiplication runs first (1 * 3 = 3), then addition (1 + 3 = 4).

# Prediction 2: print("Tahir"[::-1])
# I predict this will print rihaT.
# Explanation: A slice with step -1 reverses the string.

# Running them to verify:
print(True + True * 3)
print("Tahir"[::-1])