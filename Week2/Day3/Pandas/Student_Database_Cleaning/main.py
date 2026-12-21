
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Input and output files
INPUT_FILE = BASE_DIR / "students.csv"
OUTPUT_DIR = BASE_DIR / "output"

CLEANED_FILE = OUTPUT_DIR / "cleaned_students.csv"
REPORT_FILE = OUTPUT_DIR / "cleaning_report.txt"

# Create output folder if it does not exist
OUTPUT_DIR.mkdir(exist_ok=True)

print("Student Database Cleaning System")
print("---------------------------------")

# Load the dataset
def load_data():

    df = pd.read_csv(INPUT_FILE)

    print("\nDataset loaded successfully!")

    return df

# Detect missing values in the dataset
def detect_missing_values(df):

    print("\nMissing Values Report")
    print("---------------------")

    missing = df.isnull().sum()

    print(missing)

    total_missing = df.isnull().sum().sum()

    print("\nTotal Missing Values:", total_missing)

    return missing


# Remove duplicate records from the dataset
def remove_duplicates(df):

    before = len(df)

    df = df.drop_duplicates(
        subset="Student_ID",
        keep="first"
    )

    after = len(df)

    removed = before - after

    print("\nDuplicate Records Removed:", removed)

    return df, removed


# Clean and standardize city names in the dataset
def clean_cities(df):

    # Remove extra spaces
    df["City"] = df["City"].str.strip()

    # Standardize city names
    city_mapping = {
        "lahor": "Lahore",
        "karachi": "Karachi",
        "fsd": "Faisalabad",
        "islamabad": "Islamabad"
    }

    df["City"] = df["City"].apply(
        lambda x: city_mapping.get(x.lower(), x)
        if isinstance(x, str) else x
    )

    # Fill missing city names
    df["City"] = df["City"].fillna("Unknown")

    return df


# Clean and standardize email addresses in the dataset
def clean_emails(df):

    # Remove extra spaces
    df["Email"] = df["Email"].str.strip()

    # Convert emails to lowercase
    df["Email"] = df["Email"].str.lower()

    # Replace missing emails
    df["Email"] = df["Email"].fillna("Not Provided")

    return df

# Fill missing values in the dataset
def fill_missing_values(df):

    # Fill missing age with median
    df["Age"] = df["Age"].fillna(
        df["Age"].median()
    )

    # Fill missing marks with average
    df["Marks"] = df["Marks"].fillna(
        df["Marks"].mean()
    )

    # Convert age into integer
    df["Age"] = df["Age"].round().astype(int)

    return df


# Calculate statistics for the dataset
def calculate_statistics(df):

    print("\nStudent Statistics")
    print("------------------")

    print("Total Students:", len(df))

    print("Average Marks:", round(df["Marks"].mean(), 2))

    print("Highest Marks:", df["Marks"].max())

    print("Lowest Marks:", df["Marks"].min())

    print("Average Age:", round(df["Age"].mean(), 2))

    print("Total Cities:", df["City"].nunique())

    print("\nCity-wise Student Count:")

    print(df["City"].value_counts())


# Generate a cleaning report for the dataset
def generate_report(
    original,
    cleaned,
    duplicates_removed,
    missing_before
):

    report = []

    report.append("STUDENT DATABASE CLEANING REPORT")
    report.append("=" * 40)

    report.append(
        f"Original Records: {len(original)}"
    )

    report.append(
        f"Cleaned Records: {len(cleaned)}"
    )

    report.append(
        f"Duplicate Records Removed: {duplicates_removed}"
    )

    report.append(
        f"Missing Values Before Cleaning: {missing_before.sum()}"
    )

    report.append(
        f"Missing Values After Cleaning: {cleaned.isnull().sum().sum()}"
    )

    report.append(
        f"Average Marks Before Cleaning: {original['Marks'].mean():.2f}"
    )

    report.append(
        f"Average Marks After Cleaning: {cleaned['Marks'].mean():.2f}"
    )

    report.append(
        f"Highest Marks: {cleaned['Marks'].max()}"
    )

    report.append(
        f"Lowest Marks: {cleaned['Marks'].min()}"
    )

    report.append(
        f"Total Students After Cleaning: {len(cleaned)}"
    )

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    print("\nCleaning report generated successfully!")


# Save the cleaned dataset to a CSV file
def save_cleaned_data(df):

    df.to_csv(CLEANED_FILE, index=False)

    print("\nCleaned dataset saved successfully!")

    print("File:", CLEANED_FILE)


# Main function to execute the cleaning process
def main():

    # 1. Load original dataset
    original = load_data()

    # 2. Create a copy for cleaning
    df = original.copy()

    # 3. Display original dataset information
    print("\nOriginal Dataset Information")
    print("----------------------------")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    # 4. Detect missing values
    missing_before = detect_missing_values(df)

    # 5. Remove duplicate students
    df, duplicates_removed = remove_duplicates(df)

    # 6. Clean city names
    df = clean_cities(df)

    # 7. Clean email addresses
    df = clean_emails(df)

    # 8. Fill missing age and marks
    df = fill_missing_values(df)

    # 9. Calculate statistics
    calculate_statistics(df)

    # 10. Save cleaned CSV
    save_cleaned_data(df)

    # 11. Generate cleaning report
    generate_report(
        original,
        df,
        duplicates_removed,
        missing_before
    )

    # 12. Display final report
    print("\nFinal Cleaning Summary")
    print("----------------------")
    print("Original Records:", len(original))
    print("Cleaned Records:", len(df))
    print("Duplicates Removed:", duplicates_removed)
    print("Missing Values:", df.isnull().sum().sum())

    print("\nPROJECT COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()







