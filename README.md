# Student Management System (Tkinter GUI)

A desktop GUI version of my Student Management System, built with Python and Tkinter. The original project was a command-line program; this version reuses the same logic with a student form on the left and a student table on the right.

## About This Project

To be transparent: I did not write this GUI code by hand. I wanted to see how my existing command-line project would look as a Tkinter desktop app, so the GUI was generated with AI assistance (Muse) from my original CLI logic. I reviewed the result, tested the interface, and I am using this project to learn how Tkinter layouts, widgets, and event handling work. The underlying student-management logic — the admission rule, class teachers, search, update, and delete operations — comes from my original project.

![Student Management GUI](preview.png)

## Features

- Add a student with name, roll number, marks, and class (1–12)
- Admission rule: students scoring below 60 marks are not admitted
- Duplicate roll numbers are not allowed
- View all students in a table
- Search a student by roll number
- Update a student's marks
- Delete a student (with confirmation)
- View students class-wise
- Show the class teacher for a class
- Show the topper (highest marks)

## How to Run

Tkinter comes built into Python, so there is nothing to install.

```bash
python student_gui.py
```

## Note

Student data is stored in memory only, so it is cleared when the window is closed. Saving data to a file is a possible future improvement.

## Tech Stack

- Python
- Tkinter (ttk)
