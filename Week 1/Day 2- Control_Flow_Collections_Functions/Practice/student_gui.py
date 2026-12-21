import os
import tkinter as tk
from tkinter import messagebox, ttk
import openpyxl

FILE_NAME = "students.xlsx"
SHEET_NAME = "Students"
HEADERS = ["Student ID", "Name", "Age", "Grade", "Course"]


class StudentManagementApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("820x500")
        self.root.resizable(False, False)

        # Initialize Excel file
        self.initialize_excel()

        # --- Variables ---
        self.id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()
        self.grade_var = tk.StringVar()
        self.course_var = tk.StringVar()

        # --- UI Layout ---
        self.setup_ui()
        self.load_data_to_table()

    def initialize_excel(self):
        """Creates the Excel file with headers if it doesn't exist."""
        if not os.path.exists(FILE_NAME):
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = SHEET_NAME
            ws.append(HEADERS)
            wb.save(FILE_NAME)

    def setup_ui(self):
        # Title Header
        title_lbl = tk.Label(
            self.root,
            text="Student Management System",
            font=("Segoe UI", 16, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10,
        )
        title_lbl.pack(fill=tk.X)

        # Main Container
        main_frame = tk.Frame(self.root, padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Left Side: Input Form ---
        form_frame = tk.LabelFrame(
            main_frame,
            text="Student Details",
            font=("Segoe UI", 10, "bold"),
            padx=15,
            pady=15,
        )
        form_frame.place(x=0, y=0, width=290, height=410)

        fields = [
            ("Student ID:", self.id_var),
            ("Name:", self.name_var),
            ("Age:", self.age_var),
            ("Grade:", self.grade_var),
            ("Course:", self.course_var),
        ]

        for idx, (label_text, var) in enumerate(fields):
            tk.Label(form_frame, text=label_text, font=("Segoe UI", 10)).grid(
                row=idx, column=0, sticky="w", pady=8
            )
            entry = tk.Entry(
                form_frame, textvariable=var, font=("Segoe UI", 10), width=20
            )
            entry.grid(row=idx, column=1, pady=8, padx=(5, 0))

        # --- CRUD Buttons ---
        btn_frame = tk.Frame(form_frame)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=20)

        tk.Button(
            btn_frame,
            text="Add",
            width=10,
            bg="#27ae60",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=self.add_student,
        ).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(
            btn_frame,
            text="Update",
            width=10,
            bg="#2980b9",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=self.update_student,
        ).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(
            btn_frame,
            text="Delete",
            width=10,
            bg="#c0392b",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=self.delete_student,
        ).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(
            btn_frame,
            text="Clear",
            width=10,
            bg="#7f8c8d",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=self.clear_fields,
        ).grid(row=1, column=1, padx=5, pady=5)

        # --- Right Side: Data Table (Treeview) ---
        table_frame = tk.LabelFrame(
            main_frame,
            text="Student Records",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=10,
        )
        table_frame.place(x=305, y=0, width=485, height=410)

        scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.tree = ttk.Treeview(
            table_frame,
            columns=HEADERS,
            show="headings",
            yscrollcommand=scroll_y.set,
        )
        scroll_y.config(command=self.tree.yview)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        col_widths = [80, 130, 50, 70, 120]
        for header, width in zip(HEADERS, col_widths):
            self.tree.heading(header, text=header)
            self.tree.column(header, width=width, anchor="center")

        self.tree.pack(fill=tk.BOTH, expand=True)
        # Click a row to populate the form fields automatically
        self.tree.bind("<ButtonRelease-1>", self.on_row_select)

    # --- CRUD Operations ---
    def load_data_to_table(self):
        """READ: Refreshes the UI table with data from the Excel sheet."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        try:
            wb = openpyxl.load_workbook(FILE_NAME)
            ws = wb[SHEET_NAME]
            for row in ws.iter_rows(min_row=2, values_only=True):
                if any(row):  # Skip completely empty rows
                    self.tree.insert("", tk.END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load Excel file:\n{e}")

    def add_student(self):
        """CREATE: Adds a new student record to the Excel sheet."""
        student_id = self.id_var.get().strip()
        name = self.name_var.get().strip()
        age = self.age_var.get().strip()
        grade = self.grade_var.get().strip()
        course = self.course_var.get().strip()

        if not student_id or not name:
            messagebox.showwarning(
                "Validation Error", "Student ID and Name are required!"
            )
            return

        try:
            wb = openpyxl.load_workbook(FILE_NAME)
            ws = wb[SHEET_NAME]

            # Check for duplicate ID
            for row in ws.iter_rows(min_row=2, values_only=True):
                if str(row[0]) == student_id:
                    messagebox.showerror(
                        "Duplicate ID",
                        f"Student ID '{student_id}' already exists!",
                    )
                    return

            ws.append([student_id, name, age, grade, course])
            wb.save(FILE_NAME)

            self.load_data_to_table()
            self.clear_fields()
            messagebox.showinfo("Success", "Student added successfully!")
        except PermissionError:
            messagebox.showerror(
                "File Locked",
                "Please close 'students.xlsx' in Excel before saving.",
            )

    def update_student(self):
        """UPDATE: Modifies an existing student's details by Student ID."""
        target_id = self.id_var.get().strip()
        if not target_id:
            messagebox.showwarning(
                "Selection Required", "Enter or select a Student ID to update."
            )
            return

        try:
            wb = openpyxl.load_workbook(FILE_NAME)
            ws = wb[SHEET_NAME]
            found = False

            for row in ws.iter_rows(min_row=2):
                if str(row[0].value) == target_id:
                    found = True
                    row[1].value = self.name_var.get().strip()
                    row[2].value = self.age_var.get().strip()
                    row[3].value = self.grade_var.get().strip()
                    row[4].value = self.course_var.get().strip()
                    wb.save(FILE_NAME)
                    break

            if found:
                self.load_data_to_table()
                self.clear_fields()
                messagebox.showinfo(
                    "Success", "Student record updated successfully!"
                )
            else:
                messagebox.showerror(
                    "Not Found", f"Student ID '{target_id}' not found."
                )
        except PermissionError:
            messagebox.showerror(
                "File Locked",
                "Please close 'students.xlsx' in Excel before saving.",
            )

    def delete_student(self):
        """DELETE: Removes a student record by Student ID."""
        target_id = self.id_var.get().strip()
        if not target_id:
            messagebox.showwarning(
                "Selection Required", "Enter or select a Student ID to delete."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete Student ID '{target_id}'?",
        )
        if not confirm:
            return

        try:
            wb = openpyxl.load_workbook(FILE_NAME)
            ws = wb[SHEET_NAME]
            found = False

            for idx, row in enumerate(
                ws.iter_rows(min_row=2, values_only=True), start=2
            ):
                if str(row[0]) == target_id:
                    ws.delete_rows(idx)
                    wb.save(FILE_NAME)
                    found = True
                    break

            if found:
                self.load_data_to_table()
                self.clear_fields()
                messagebox.showinfo(
                    "Success", f"Student ID '{target_id}' deleted successfully!"
                )
            else:
                messagebox.showerror(
                    "Not Found", f"Student ID '{target_id}' not found."
                )
        except PermissionError:
            messagebox.showerror(
                "File Locked",
                "Please close 'students.xlsx' in Excel before saving.",
            )

    def on_row_select(self, event):
        """Fills the input boxes when a row in the table is clicked."""
        selected_item = self.tree.focus()
        if selected_item:
            values = self.tree.item(selected_item, "values")
            if len(values) >= 5:
                self.id_var.set(values[0])
                self.name_var.set(values[1])
                self.age_var.set(values[2])
                self.grade_var.set(values[3])
                self.course_var.set(values[4])

    def clear_fields(self):
        """Clears all entry boxes."""
        self.id_var.set("")
        self.name_var.set("")
        self.age_var.set("")
        self.grade_var.set("")
        self.course_var.set("")


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementApp(root)
    root.mainloop()
