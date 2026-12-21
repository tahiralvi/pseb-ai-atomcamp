
# ==========================================
# NETFLIX DATA ANALYSIS APPLICATION
# Main Program
# ==========================================

from modules.exploratory_analysis import (
    load_dataset,
    run_exploratory_analysis
)

# Dataset location
file_path = "data/netflix_titles.csv"

# Load Netflix dataset
df = load_dataset(file_path)

# Run exploratory analysis
run_exploratory_analysis(df)

print("\n================================")
print("EXPLORATORY ANALYSIS COMPLETED!")
print("================================")
