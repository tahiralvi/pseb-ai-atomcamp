
# ==========================================
# NETFLIX DATA ANALYSIS PROJECT
# Module 1: Exploratory Data Analysis
# ==========================================

import pandas as pd
import numpy as np


# ==========================================
# 1. LOAD DATASET
# ==========================================

def load_dataset(file_path):

    df = pd.read_csv(file_path)

    print("\nNetflix Dataset Loaded Successfully!")

    return df


# ==========================================
# 2. DATASET SHAPE
# ==========================================

def dataset_shape(df):

    print("\n========== DATASET SHAPE ==========")

    rows, columns = df.shape

    print("Total Rows:", rows)
    print("Total Columns:", columns)


# ==========================================
# 3. COLUMN INFORMATION
# ==========================================

def column_information(df):

    print("\n========== COLUMN INFORMATION ==========")

    print("Column Names:")

    for column in df.columns:

        print(column)

    print("\nData Types:")

    print(df.dtypes)


# ==========================================
# 4. MISSING VALUES ANALYSIS
# ==========================================

def missing_values(df):

    print("\n========== MISSING VALUES ==========")

    missing = df.isnull().sum()

    percentage = (missing / len(df)) * 100

    report = pd.DataFrame({
        "Missing Values": missing,
        "Percentage": percentage.round(2)
    })

    print(report.sort_values(
        by="Missing Values",
        ascending=False
    ))


# ==========================================
# 5. DUPLICATE RECORDS
# ==========================================

def duplicate_records(df):

    print("\n========== DUPLICATE RECORDS ==========")

    total_duplicates = df.duplicated().sum()

    print("Total Duplicate Rows:", total_duplicates)

    if "show_id" in df.columns:

        duplicate_ids = df["show_id"].duplicated().sum()

        print("Duplicate Show IDs:", duplicate_ids)


# ==========================================
# 6. UNIQUE VALUES ANALYSIS
# ==========================================

def unique_values(df):

    print("\n========== UNIQUE VALUES ==========")

    for column in df.columns:

        total_unique = df[column].nunique()

        print(column, ":", total_unique)


# ==========================================
# 7. STATISTICAL ANALYSIS
# ==========================================

def statistical_analysis(df):

    print("\n========== STATISTICAL ANALYSIS ==========")

    print(df.describe())

    print("\nNumPy Calculations:")

    if "release_year" in df.columns:

        years = pd.to_numeric(
            df["release_year"],
            errors="coerce"
        ).dropna().to_numpy()

        if len(years) > 0:

            print("Average Release Year:", np.mean(years))
            print("Minimum Release Year:", np.min(years))
            print("Maximum Release Year:", np.max(years))
            print("Median Release Year:", np.median(years))
            print("Standard Deviation:", np.std(years))


# ==========================================
# 8. MOVIES VS TV SHOWS
# ==========================================

def content_type_analysis(df):

    print("\n========== CONTENT TYPE ANALYSIS ==========")

    content_counts = df["type"].value_counts()

    print(content_counts)

    print("\nContent Percentages:")

    print((df["type"].value_counts(normalize=True) * 100).round(2))


# ==========================================
# 9. RELEASE YEAR ANALYSIS
# ==========================================

def release_year_analysis(df):

    print("\n========== RELEASE YEAR ANALYSIS ==========")

    years = pd.to_numeric(
        df["release_year"],
        errors="coerce"
    )

    print("Oldest Release Year:", years.min())

    print("Latest Release Year:", years.max())

    print("\nTop 10 Release Years:")

    print(years.value_counts().head(10))


# ==========================================
# 10. RUN ALL ANALYSIS FUNCTIONS
# ==========================================

def run_exploratory_analysis(df):

    dataset_shape(df)

    column_information(df)

    missing_values(df)

    duplicate_records(df)

    unique_values(df)

    statistical_analysis(df)

    content_type_analysis(df)

    release_year_analysis(df)
