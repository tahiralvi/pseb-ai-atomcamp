
import numpy as np

# Student records

students = [
    {"name": "Ali", "math": 85, "science": 90, "english": 78},
    {"name": "Ahmed", "math": 75, "science": 80, "english": 88},
    {"name": "Sara", "math": 95, "science": 92, "english": 90},
    {"name": "Ayesha", "math": 65, "science": 70, "english": 75},
    {"name": "Usman", "math": 80, "science": 85, "english": 82}
]

# Convert marks into NumPy array

marks = np.array([
    [student["math"], student["science"], student["english"]]
    for student in students
])

# Display data

print("STUDENT PERFORMANCE ANALYZER")
print("-----------------------------")

print("Student Marks:")
print(marks)

# Calculate average

print("\nClass Average:", np.mean(marks))

# Highest marks

print("Maximum Marks:", np.max(marks))

# Lowest marks

print("Minimum Marks:", np.min(marks))

# Average marks of each student

print("\nIndividual Student Averages:")

for student in students:

    student_marks = np.array([
        student["math"],
        student["science"],
        student["english"]
    ])

    average = np.mean(student_marks)

    print(student["name"], ":", average)
