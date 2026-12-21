import os
import openpyxl

FILE_NAME = "students.xlsx"
SHEET_NAME = "Students"


def initialize_excel():
    """Creates the Excel file with headers if it doesn't exist."""
    if not os.path.exists(FILE_NAME):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = SHEET_NAME
        # Define column headers
        headers = ["Student ID", "Name", "Age", "Grade", "Course"]
        ws.append(headers)
        wb.save(FILE_NAME)


def add_student():
    """CREATE: Adds a new student record to the Excel sheet."""
    wb = openpyxl.load_workbook(FILE_NAME)
    ws = wb[SHEET_NAME]

    student_id = input("Enter Student ID: ").strip()

    # Check for duplicate ID
    for row in ws.iter_rows(min_row=2, values_only=True):
        if str(row[0]) == student_id:
            print(f"Error: Student ID '{student_id}' already exists!")
            return

    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    grade = input("Enter Grade: ").strip()
    course = input("Enter Course: ").strip()

    ws.append([student_id, name, age, grade, course])
    wb.save(FILE_NAME)
    print("Student added successfully!")


def view_students():
    """READ: Displays all student records from the Excel sheet."""
    wb = openpyxl.load_workbook(FILE_NAME)
    ws = wb[SHEET_NAME]

    rows = list(ws.iter_rows(values_only=True))
    if len(rows) <= 1:
        print("\nNo student records found.")
        return

    print("\n" + "-" * 65)
    print(
        f"{rows[0][0]:<12} | {rows[0][1]:<20} | {rows[0][2]:<5} | {rows[0][3]:<7} | {rows[0][4]:<15}"
    )
    print("-" * 65)

    for row in rows[1:]:
        print(
            f"{str(row[0]):<12} | {str(row[1]):<20} | {str(row[2]):<5} | {str(row[3]):<7} | {str(row[4]):<15}"
        )
    print("-" * 65)


def update_student():
    """UPDATE: Modifies an existing student's details by Student ID."""
    wb = openpyxl.load_workbook(FILE_NAME)
    ws = wb[SHEET_NAME]

    target_id = input("Enter the Student ID to update: ").strip()
    found = False

    for row in ws.iter_rows(min_row=2):
        if str(row[0].value) == target_id:
            found = True
            print(
                f"Current Details -> Name: {row[1].value}, Age: {row[2].value}, Grade: {row[3].value}, Course: {row[4].value}"
            )
            print("(Leave blank to keep current value)")

            new_name = input("Enter New Name: ").strip()
            new_age = input("Enter New Age: ").strip()
            new_grade = input("Enter New Grade: ").strip()
            new_course = input("Enter New Course: ").strip()

            if new_name:
                row[1].value = new_name
            if new_age:
                row[2].value = new_age
            if new_grade:
                row[3].value = new_grade
            if new_course:
                row[4].value = new_course

            wb.save(FILE_NAME)
            print("Student record updated successfully!")
            break

    if not found:
        print(f"Student ID '{target_id}' not found.")


def delete_student():
    """DELETE: Removes a student record by Student ID."""
    wb = openpyxl.load_workbook(FILE_NAME)
    ws = wb[SHEET_NAME]

    target_id = input("Enter the Student ID to delete: ").strip()
    found = False

    # Enumerate starting from row 2 to get the exact Excel row index
    for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        if str(row[0]) == target_id:
            ws.delete_rows(idx)
            wb.save(FILE_NAME)
            print(f"Student ID '{target_id}' deleted successfully!")
            found = True
            break

    if not found:
        print(f"Student ID '{target_id}' not found.")


def main():
    initialize_excel()
    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student (Create)")
        print("2. View All Students (Read)")
        print("3. Update Student (Update)")
        print("4. Delete Student (Delete)")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
