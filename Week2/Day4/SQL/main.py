
import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Students (
    Student_ID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Age INTEGER,
    Marks REAL
)
""")

# Student data
students = [
    (1, "Ali", 20, 85.5),
    (2, "Ahmed", 21, 78.0),
    (3, "Sara", 19, 92.5),
    (4, "Ayesha", 22, 88.0),
    (5, "Usman", 20, 75.5),
    (6, "Fatima", 21, 95.0),
    (7, "Hassan", 23, 68.5),
    (8, "Zainab", 20, 89.5),
    (9, "Bilal", 22, 81.0),
    (10, "Hina", 19, 90.0)
]

# Insert records
cursor.executemany("""
INSERT OR IGNORE INTO Students
(Student_ID, Name, Age, Marks)
VALUES (?, ?, ?, ?)
""", students)

conn.commit()

# Display records
# cursor.execute("SELECT Name, Age FROM Students")
# cursor.execute("SELECT Name, Age FROM Students")
# cursor.execute("SELECT Name, Age FROM Students WHERE Age > 19 ORDER BY Age DESC")
cursor.execute("SELECT Age, COUNT(*) AS Total_Students, AVG(Marks) AS Average_Marks FROM Students GROUP BY Age")
records = cursor.fetchall()

print("\n===== STUDENT DATABASE =====")

for student in records:
    print(student)

print("\nTotal Students:", len(records))

# Close connection
conn.close()
