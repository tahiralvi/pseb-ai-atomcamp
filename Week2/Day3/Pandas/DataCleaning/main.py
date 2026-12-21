import pandas as pd

# Create sample student dataset
data = {
    "Name": ["Ali", "Ahmed", "Sara", "Ali", "Fatima", "Usman"],
    "Age": [20, 22, None, 20, 25, None],
    "City": ["Lahore", "Karachi", " Lahore ", "Lahore", None, "Faisalabad"],
    "Marks": [85, 90, 78, 85, None, 88],
    "Email": [
        "ali@gmail.com",
        "ahmed@gmail.com",
        None,
        "ali@gmail.com",
        "fatima@gmail.com",
        "usman@gmail.com"
    ]
}

df = pd.DataFrame(data)

print(df)

print("Null Data:", df.isnull())
