
import pandas as pd
import random
from pathlib import Path

# Create project folder path
BASE_DIR = Path(__file__).resolve().parent

# Set CSV file path
CSV_FILE = BASE_DIR / "students.csv"

random.seed(42)

# Student names
names = [
    "Ali", "Ahmed", "Sara", "Fatima", "Usman",
    "Hassan", "Ayesha", "Zain", "Hira", "Bilal",
    "Amna", "Hamza", "Maryam", "Saad", "Noor",
    "Abdullah", "Zoya", "Danish", "Iqra", "Umar"
]

# City names (some intentionally incorrect)
cities = [
    "Lahore", "Karachi", "Faisalabad",
    "Islamabad", "Multan", "Peshawar",
    "Quetta", "Lahor", "Fsd", "karachi",
    " Lahore ", "ISLAMABAD"
]

# Generate student records
students = []

for i in range(1, 251):

    name = random.choice(names)
    city = random.choice(cities)

    age = random.randint(18, 25)
    marks = random.randint(30, 100)

    email = name.lower() + str(i) + "@gmail.com"

    student = {
        "Student_ID": i,
        "Name": name,
        "Age": age,
        "City": city,
        "Email": email,
        "Marks": marks
    }

    students.append(student)

# Convert list into DataFrame
df = pd.DataFrame(students)

# Add missing values
for column in ["Age", "City", "Email", "Marks"]:

    indexes = random.sample(range(len(df)), 10)

    df.loc[indexes, column] = None

# Add 10 duplicate records
duplicate_records = df.sample(
    n=10,
    random_state=42
)

df = pd.concat(
    [df, duplicate_records],
    ignore_index=True
)

# Save CSV file
df.to_csv(CSV_FILE, index=False)

# Display results
print("\n================================")
print("STUDENT DATASET GENERATED")
print("================================")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFirst 5 Student Records:")
print(df.head())

print("\nCSV File Location:")
print(CSV_FILE)

print("\nDataset created successfully!")
