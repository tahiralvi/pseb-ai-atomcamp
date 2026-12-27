import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. Load the dataset
df = pd.read_csv("students_2_with_marks.csv")

# 2. Handle missing values in the two feature columns
df["hours"] = df["hours"].fillna(df["hours"].mean())
df["attendance"] = df["attendance"].fillna(df["attendance"].mean())
df = df.dropna(subset=["result"])

# 3. Prepare features (attendance and hours only) and target (result)
X = df[["attendance", "hours"]]
y = df["result"].map({"Pass": 1, "Fail": 0})

# 4. Split data and train the model
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test))
print(f"Model trained successfully! Test Accuracy: {accuracy * 100:.2f}%\n")

# 5. Take new student details as input
print("--- Enter New Student Details ---")
attendance = float(input("Attendance % (e.g., 45 to 100): "))
hours = float(input("Study Hours (e.g., 1 to 10): "))

# 6. Format input and predict
new_student = pd.DataFrame([{"attendance": attendance, "hours": hours}])

prediction = model.predict(new_student)[0]
probabilities = model.predict_proba(new_student)[0]

result = "Pass" if prediction == 1 else "Fail"
confidence = probabilities[prediction] * 100

print("\n--- Prediction Result ---")
print(f"Predicted Result: {result} ({confidence:.1f}% confidence)")