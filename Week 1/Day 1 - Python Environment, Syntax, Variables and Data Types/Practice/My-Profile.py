from datetime import datetime, date

def calculate_age(birth_date_str: str) -> int:
  # Convert string (YYYY-MM-DD) to a date object
  birth_date = datetime.strptime(birth_date_str, "%Y-%m-%d").date()
  today = date.today()

  # Subtract years, then subtract 1 if the birthday hasn't happened yet this year
  age = (
      today.year
      - birth_date.year
      - ((today.month, today.day) < (birth_date.month, birth_date.day))
  )
  return age


# Profile Output
my_name = input("Enter your name:")
my_education = input("Enter your latest education:")
my_profession = input("Enter your work/job role:")
dob = input("Enter your birth date (YYYY-MM-DD):")


print(f"My Name is: {my_name}")
print(f"My my_education is: {my_education}")
print(f"My my_profession is: {my_profession}")
print(f"You are {calculate_age(dob)} years old.")

