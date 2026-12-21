import pandas as pd

# Load CSV file
df = pd.read_csv(r"C:\Users\RIPHAH-FSD\Desktop\PSEB-AI-BootCamp\Day3\Pandas\DataFrame\people_dataset_200.csv")

# Display first 5 records
print(df.head())

# Display all columns
print(df.columns)

# Total people
print("Total People:", len(df))

# Average age
print("Average Age:", df["age"].mean())

# Minimum age
print("Minimum Age:", df["age"].min())

# Maximum age
print("Maximum Age:", df["age"].max())

# People by country
print(df["country"].value_counts())

# People by profession
print(df["profession"].value_counts())
