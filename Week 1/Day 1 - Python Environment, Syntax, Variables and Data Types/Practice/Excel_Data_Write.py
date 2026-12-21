import pandas as pd

# Sample data

data = [
    {
        "Student ID": "STU-001",
        "Full Name": "Ayesha Tariq",
        "Age": 19,
        "Class": "BSCS-2A",
        "Email": "ayesha.tariq@example.edu.pk",
        "Phone": "+92-300-1112233",
        "Math": 88,
        "Science": 92,
        "English": 85,
    },
    {
        "Student ID": "STU-002",
        "Full Name": "Bilal Ahmed",
        "Age": 20,
        "Class": "BSCS-2A",
        "Email": "bilal.ahmed@example.edu.pk",
        "Phone": "+92-301-2223344",
        "Math": 76,
        "Science": 81,
        "English": 79,
    },
    {
        "Student ID": "STU-003",
        "Full Name": "Zainab Mahmood",
        "Age": 18,
        "Class": "BSIT-1B",
        "Email": "zainab.mahmood@example.edu.pk",
        "Phone": "+92-302-3334455",
        "Math": 94,
        "Science": 89,
        "English": 91,
    },
    {
        "Student ID": "STU-004",
        "Full Name": "Hamza Raza",
        "Age": 21,
        "Class": "BSSE-3A",
        "Email": "hamza.raza@example.edu.pk",
        "Phone": "+92-303-4445566",
        "Math": 68,
        "Science": 74,
        "English": 72,
    },
    {
        "Student ID": "STU-005",
        "Full Name": "Hira Siddiqui",
        "Age": 19,
        "Class": "BSCS-2A",
        "Email": "hira.siddiqui@example.edu.pk",
        "Phone": "+92-304-5556677",
        "Math": 85,
        "Science": 87,
        "English": 90,
    },
]


# Create a DataFrame
df = pd.DataFrame(data)

# Save to Excel (index=False prevents adding an extra row-number column)
df.to_excel("studnets.xlsx", index=True)

print("Data has been Saved into the Excel.")
