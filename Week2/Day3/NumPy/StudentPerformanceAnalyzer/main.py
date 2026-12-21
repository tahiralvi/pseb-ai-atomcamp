
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np


# ==========================================
# STUDENT MARKS ANALYSIS SYSTEM
# ==========================================

students = []

subjects = [
    "English",
    "Mathematics",
    "Science",
    "Computer",
    "Urdu"
]


# ==========================================
# FUNCTION 1: ADD STUDENT
# ==========================================

def add_student():

    name = name_entry.get().strip()

    if not name:
        messagebox.showerror("Error", "Please enter student name")
        return

    try:
        marks = [
            float(english_entry.get()),
            float(math_entry.get()),
            float(science_entry.get()),
            float(computer_entry.get()),
            float(urdu_entry.get())
        ]

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numeric marks in all fields"
        )
        return

    # Validate marks
    if any(mark < 0 or mark > 100 for mark in marks):
        messagebox.showerror(
            "Invalid Marks",
            "Marks must be between 0 and 100"
        )
        return

    # Create NumPy array
    marks_array = np.array(marks, dtype=float)

    # Calculate student statistics
    average = np.mean(marks_array)
    total = np.sum(marks_array)
    highest = np.max(marks_array)
    lowest = np.min(marks_array)

    # Store student data
    student = {
        "name": name,
        "marks": marks_array,
        "average": average,
        "total": total,
        "highest": highest,
        "lowest": lowest
    }

    students.append(student)

    update_table()
    clear_fields()

    messagebox.showinfo(
        "Success",
        "Student added successfully!"
    )


# ==========================================
# FUNCTION 2: UPDATE STUDENT TABLE
# ==========================================

def update_table():

    for item in table.get_children():
        table.delete(item)

    # Sort students by average marks
    sorted_students = sorted(
        students,
        key=lambda student: student["average"],
        reverse=True
    )

    for rank, student in enumerate(sorted_students, start=1):

        table.insert(
            "",
            tk.END,
            values=(
                rank,
                student["name"],
                student["marks"][0],
                student["marks"][1],
                student["marks"][2],
                student["marks"][3],
                student["marks"][4],
                round(student["average"], 2),
                round(student["total"], 2)
            )
        )


# ==========================================
# FUNCTION 3: CLEAR INPUT FIELDS
# ==========================================

def clear_fields():

    name_entry.delete(0, tk.END)

    for entry in mark_entries:
        entry.delete(0, tk.END)


# ==========================================
# FUNCTION 4: CLASS STATISTICS
# ==========================================

def analyze_data():

    if not students:
        messagebox.showwarning(
            "No Data",
            "Please add students first"
        )
        return

    # Combine all student marks into NumPy array
    all_marks = np.array([
        student["marks"] for student in students
    ])

    # Flatten into one-dimensional array
    marks = all_marks.flatten()

    # NumPy statistical functions
    mean = np.mean(marks)
    average = np.average(marks)
    minimum = np.min(marks)
    maximum = np.max(marks)
    median = np.median(marks)
    std_dev = np.std(marks)
    variance = np.var(marks)
    total = np.sum(marks)

    # Display results
    result_text.set(
        f"Total Students: {len(students)}\n"
        f"Total Marks: {total:.2f}\n"
        f"Mean: {mean:.2f}\n"
        f"Average: {average:.2f}\n"
        f"Minimum Marks: {minimum:.2f}\n"
        f"Maximum Marks: {maximum:.2f}\n"
        f"Median: {median:.2f}\n"
        f"Standard Deviation: {std_dev:.2f}\n"
        f"Variance: {variance:.2f}"
    )


# ==========================================
# FUNCTION 5: DELETE SELECTED STUDENT
# ==========================================

def delete_student():

    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Selection",
            "Please select a student to delete"
        )
        return

    item = selected[0]

    student_name = table.item(item, "values")[1]

    for student in students:
        if student["name"] == student_name:
            students.remove(student)
            break

    update_table()

    result_text.set("Student deleted. Analyze data again.")


# ==========================================
# FUNCTION 6: CLEAR ALL STUDENTS
# ==========================================

def clear_all():

    if not students:
        return

    confirm = messagebox.askyesno(
        "Confirm",
        "Are you sure you want to delete all students?"
    )

    if confirm:
        students.clear()
        update_table()
        result_text.set("All student records cleared.")


# ==========================================
# GUI WINDOW
# ==========================================

root = tk.Tk()

root.title("Student Marks Analysis System")

root.geometry("1100x750")

root.configure(bg="#F0F4F8")


# ==========================================
# MAIN TITLE
# ==========================================

title = tk.Label(
    root,
    text="STUDENT MARKS ANALYSIS SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#17365D",
    fg="white",
    pady=15
)

title.pack(fill="x")


# ==========================================
# INPUT FRAME
# ==========================================

input_frame = tk.LabelFrame(
    root,
    text="Student Information",
    font=("Arial", 12, "bold"),
    bg="#F0F4F8",
    padx=15,
    pady=10
)

input_frame.pack(fill="x", padx=20, pady=15)


# Student name
tk.Label(
    input_frame,
    text="Student Name:",
    bg="#F0F4F8",
    font=("Arial", 10)
).grid(row=0, column=0, padx=5, pady=8)

name_entry = tk.Entry(
    input_frame,
    width=20,
    font=("Arial", 10)
)

name_entry.grid(row=0, column=1, padx=5)


# Subject input fields
mark_entries = []

entries_info = [
    ("English", 0, 2),
    ("Mathematics", 0, 4),
    ("Science", 1, 0),
    ("Computer", 1, 2),
    ("Urdu", 1, 4)
]

for subject, row, column in entries_info:

    tk.Label(
        input_frame,
        text=subject + ":",
        bg="#F0F4F8",
        font=("Arial", 10)
    ).grid(
        row=row,
        column=column,
        padx=5,
        pady=8
    )

    entry = tk.Entry(
        input_frame,
        width=12,
        font=("Arial", 10)
    )

    entry.grid(
        row=row,
        column=column + 1,
        padx=5
    )

    mark_entries.append(entry)


# Assign subject entries
english_entry = mark_entries[0]
math_entry = mark_entries[1]
science_entry = mark_entries[2]
computer_entry = mark_entries[3]
urdu_entry = mark_entries[4]


# ==========================================
# BUTTON FRAME
# ==========================================

button_frame = tk.Frame(root, bg="#F0F4F8")

button_frame.pack(pady=5)


tk.Button(
    button_frame,
    text="Add Student",
    command=add_student,
    bg="#198754",
    fg="white",
    width=15
).grid(row=0, column=0, padx=5)


tk.Button(
    button_frame,
    text="Analyze Data",
    command=analyze_data,
    bg="#0D6EFD",
    fg="white",
    width=15
).grid(row=0, column=1, padx=5)


tk.Button(
    button_frame,
    text="Delete Student",
    command=delete_student,
    bg="#DC3545",
    fg="white",
    width=15
).grid(row=0, column=2, padx=5)


tk.Button(
    button_frame,
    text="Clear Fields",
    command=clear_fields,
    bg="#6C757D",
    fg="white",
    width=15
).grid(row=0, column=3, padx=5)


tk.Button(
    button_frame,
    text="Clear All",
    command=clear_all,
    bg="#343A40",
    fg="white",
    width=15
).grid(row=0, column=4, padx=5)


# ==========================================
# STUDENT DATA TABLE
# ==========================================

table_frame = tk.LabelFrame(
    root,
    text="Student Records and Ranking",
    font=("Arial", 12, "bold"),
    bg="#F0F4F8",
    padx=10,
    pady=10
)

table_frame.pack(fill="both", expand=True, padx=20, pady=10)


columns = (
    "Rank",
    "Name",
    "English",
    "Math",
    "Science",
    "Computer",
    "Urdu",
    "Average",
    "Total"
)


table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=10
)


for column in columns:

    table.heading(column, text=column)

    table.column(
        column,
        width=100,
        anchor="center"
    )


table.pack(fill="both", expand=True)


# ==========================================
# STATISTICS FRAME
# ==========================================

stats_frame = tk.LabelFrame(
    root,
    text="Class Statistical Analysis - NumPy",
    font=("Arial", 12, "bold"),
    bg="#E2EAF3",
    padx=15,
    pady=10
)

stats_frame.pack(fill="x", padx=20, pady=10)


result_text = tk.StringVar()

result_text.set(
    "Click Analyze Data to view statistics."
)


result_label = tk.Label(
    stats_frame,
    textvariable=result_text,
    font=("Arial", 11),
    bg="#E2EAF3",
    fg="#17365D",
    justify="left"
)

result_label.pack(anchor="w")


# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()
