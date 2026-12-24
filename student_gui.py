import tkinter as tk
from tkinter import ttk, messagebox


# ---------------- Same Student class as CLI version ----------------
class Student:
    college = "United Institute Of Management"

    def __init__(self, name, roll, marks, classes):
        self.name = name
        self.roll = roll
        self.marks = marks
        self.classes = classes


# ---------------- Same School logic, without input()/print() ----------------
class School:
    def __init__(self):
        self.students = []
        self.class_teachers = {
            1: "Anjali Sharma",
            2: "Rahul Verma",
            3: "Priya Singh",
            4: "Amit Kumar",
            5: "Neha Gupta",
            6: "Rohit Mishra",
            7: "Pooja Vishwakarma",
            8: "Arjun Pandey",
            9: "Sneha Patel",
            10: "Vikash Tiwari",
            11: "Kavita Joshi",
            12: "Saurabh Saxena",
        }

    def add_student(self, name, roll, marks, classes):
        # Same admission rule as CLI: marks below 60 = not added
        if marks < 60:
            return False, "Not qualified in admission test (marks below 60)."
        if self.search_student(roll) is not None:
            return False, f"Roll number {roll} already exists."
        self.students.append(Student(name, roll, marks, classes))
        return True, "Student added successfully."

    def search_student(self, roll):
        for student in self.students:
            if student.roll == roll:
                return student
        return None

    def update_marks(self, roll, new_marks):
        student = self.search_student(roll)
        if student is None:
            return False, "Student not found. Marks can't be updated."
        student.marks = new_marks
        return True, "Marks updated successfully."

    def delete_student(self, roll):
        student = self.search_student(roll)
        if student is None:
            return False, "Student not found."
        self.students.remove(student)
        return True, "Student removed successfully."

    def class_wise_students(self, class_no):
        return [s for s in self.students if s.classes == class_no]

    def topper(self):
        if not self.students:
            return None
        return max(self.students, key=lambda s: s.marks)

    def class_teacher(self, class_no):
        return self.class_teachers.get(class_no)


# ---------------- GUI window ----------------
class StudentApp:
    def __init__(self, root):
        self.school = School()
        self.root = root
        root.title("Student Management System")
        root.geometry("980x620")
        root.minsize(900, 580)

        title = tk.Label(root, text="🎓 Student Management System",
                         font=("Segoe UI", 16, "bold"), pady=10)
        title.pack()

        main = tk.Frame(root, padx=12, pady=6)
        main.pack(fill="both", expand=True)

        # ----- Left side: form -----
        form = tk.LabelFrame(main, text="Student Details", padx=12, pady=12)
        form.pack(side="left", fill="y")

        self.name_entry = self._add_field(form, "Name:", 0)
        self.roll_entry = self._add_field(form, "Roll No.:", 1)
        self.marks_entry = self._add_field(form, "Marks:", 2)
        self.class_entry = self._add_field(form, "Class (1-12):", 3)

        buttons = [
            ("Add Student", self.add_student),
            ("View All", self.view_all),
            ("Search by Roll", self.search_student),
            ("Update Marks", self.update_marks),
            ("Delete Student", self.delete_student),
            ("Class-wise Students", self.class_wise),
            ("Show Class Teacher", self.show_teacher),
            ("Show Topper", self.show_topper),
            ("Clear Form", self.clear_form),
        ]
        for i, (text, command) in enumerate(buttons):
            tk.Button(form, text=text, width=24, command=command).grid(
                row=4 + i, column=0, columnspan=2, pady=3)

        # ----- Right side: table -----
        table_frame = tk.Frame(main, padx=10)
        table_frame.pack(side="left", fill="both", expand=True)

        columns = ("name", "roll", "marks", "class", "college")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings")
        for col, heading, width in [
            ("name", "Name", 150),
            ("roll", "Roll No.", 80),
            ("marks", "Marks", 70),
            ("class", "Class", 60),
            ("college", "College", 270),
        ]:
            self.table.heading(col, text=heading)
            self.table.column(col, width=width, anchor="center")
        self.table.pack(fill="both", expand=True)

        self.status = tk.Label(root, text="Add a student to begin.",
                               anchor="w", padx=12, pady=6)
        self.status.pack(fill="x")

    def _add_field(self, parent, label, row):
        tk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=4)
        entry = tk.Entry(parent, width=24)
        entry.grid(row=row, column=1, pady=4)
        return entry

    # ----- Helpers -----
    def _read_form(self):
        """Read form fields. Returns (name, roll, marks, class) or None."""
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Please enter the student's name.")
            return None
        try:
            roll = int(self.roll_entry.get())
            marks = int(self.marks_entry.get())
            classes = int(self.class_entry.get())
        except ValueError:
            messagebox.showerror(
                "Error", "Roll, Marks and Class must be numbers.")
            return None
        if not 1 <= classes <= 12:
            messagebox.showerror("Error", "Class must be between 1 and 12.")
            return None
        return name, roll, marks, classes

    def _read_roll(self):
        try:
            return int(self.roll_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a valid roll number.")
            return None

    def _show_students(self, students):
        for row in self.table.get_children():
            self.table.delete(row)
        for s in students:
            self.table.insert("", "end",
                              values=(s.name, s.roll, s.marks, s.classes,
                                      s.college))

    def _say(self, ok, message):
        self.status.config(text=message)
        if ok:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showwarning("Not done", message)

    # ----- Button actions -----
    def add_student(self):
        data = self._read_form()
        if data is None:
            return
        ok, message = self.school.add_student(*data)
        self._say(ok, message)
        if ok:
            self.view_all()
            self.clear_form()

    def view_all(self):
        self._show_students(self.school.students)
        self.status.config(
            text=f"Showing {len(self.school.students)} student(s).")

    def search_student(self):
        roll = self._read_roll()
        if roll is None:
            return
        student = self.school.search_student(roll)
        if student is None:
            self._say(False, "Student not found.")
        else:
            self._show_students([student])
            self.status.config(text=f"Student found: {student.name}")

    def update_marks(self):
        roll = self._read_roll()
        if roll is None:
            return
        try:
            new_marks = int(self.marks_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter new marks as a number.")
            return
        ok, message = self.school.update_marks(roll, new_marks)
        self._say(ok, message)
        if ok:
            self.view_all()

    def delete_student(self):
        roll = self._read_roll()
        if roll is None:
            return
        if not messagebox.askyesno("Confirm",
                                   f"Delete student with roll {roll}?"):
            return
        ok, message = self.school.delete_student(roll)
        self._say(ok, message)
        if ok:
            self.view_all()

    def class_wise(self):
        try:
            class_no = int(self.class_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a class number (1-12).")
            return
        students = self.school.class_wise_students(class_no)
        self._show_students(students)
        self.status.config(
            text=f"Class {class_no}: {len(students)} student(s).")

    def show_teacher(self):
        try:
            class_no = int(self.class_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a class number (1-12).")
            return
        teacher = self.school.class_teacher(class_no)
        if teacher is None:
            self._say(False, "Invalid class.")
        else:
            self._say(True, f"Class {class_no} teacher: {teacher}")

    def show_topper(self):
        topper = self.school.topper()
        if topper is None:
            self._say(False, "No records added yet.")
        else:
            self._show_students([topper])
            self._say(True, f"Topper: {topper.name} "
                            f"(Roll {topper.roll}, Marks {topper.marks})")

    def clear_form(self):
        for entry in (self.name_entry, self.roll_entry,
                      self.marks_entry, self.class_entry):
            entry.delete(0, tk.END)
        self.name_entry.focus()


if __name__ == "__main__":
    root = tk.Tk()
    StudentApp(root)
    root.mainloop()
