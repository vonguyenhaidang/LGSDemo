import tkinter as tk
from tkinter import messagebox

FILE_NAME = "students.txt"

# -------------------------
# Colors (Pastel Theme)
# -------------------------
BG_COLOR = "#F7F7FB"        # light lavender
FRAME_COLOR = "#E6E6FA"     # soft lavender
BTN_COLOR = "#B5EAD7"       # pastel mint
BTN_HOVER = "#A0D8C0"
ENTRY_COLOR = "#FFF0F5"     # pastel pink
TEXT_COLOR = "#4B4B4B"

# -------------------------
# Functions
# -------------------------

def load_students():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return [line.strip().split(",") for line in file.readlines()]
    except:
        return []

def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in students:
            file.write(",".join(student) + "\n")

def refresh_list():
    listbox.delete(0, tk.END)
    for student in students:
        listbox.insert(tk.END, f"{student[0]} | {student[1]} | {student[2]}")

def add_student():
    name = entry_name.get()
    age = entry_age.get()
    grade = entry_grade.get()

    if not name or not age or not grade:
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    students.append([name, age, grade])
    save_students(students)
    refresh_list()
    clear_fields()

def delete_student():
    selected = listbox.curselection()
    if not selected:
        return

    students.pop(selected[0])
    save_students(students)
    refresh_list()

def update_student():
    selected = listbox.curselection()
    if not selected:
        return

    index = selected[0]
    students[index] = [
        entry_name.get(),
        entry_age.get(),
        entry_grade.get()
    ]
    save_students(students)
    refresh_list()

def select_student(event):
    selected = listbox.curselection()
    if not selected:
        return

    student = students[selected[0]]

    entry_name.delete(0, tk.END)
    entry_name.insert(0, student[0])

    entry_age.delete(0, tk.END)
    entry_age.insert(0, student[1])

    entry_grade.delete(0, tk.END)
    entry_grade.insert(0, student[2])

def clear_fields():
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_grade.delete(0, tk.END)

# -------------------------
# GUI Setup
# -------------------------

root = tk.Tk()
root.title("🌸 Student Manager")
root.geometry("520x420")
root.configure(bg=BG_COLOR)

# Title
title = tk.Label(root, text="Student Management System",
                 bg=BG_COLOR, fg=TEXT_COLOR,
                 font=("Helvetica", 16, "bold"))
title.pack(pady=10)

# Input Frame
frame_inputs = tk.Frame(root, bg=FRAME_COLOR, padx=10, pady=10)
frame_inputs.pack(pady=10, padx=10, fill="x")

def styled_entry(parent):
    return tk.Entry(parent, bg=ENTRY_COLOR, relief="flat", font=("Helvetica", 10))

tk.Label(frame_inputs, text="Name", bg=FRAME_COLOR).grid(row=0, column=0, pady=5)
entry_name = styled_entry(frame_inputs)
entry_name.grid(row=0, column=1, pady=5)

tk.Label(frame_inputs, text="Age", bg=FRAME_COLOR).grid(row=1, column=0, pady=5)
entry_age = styled_entry(frame_inputs)
entry_age.grid(row=1, column=1, pady=5)

tk.Label(frame_inputs, text="Grade", bg=FRAME_COLOR).grid(row=2, column=0, pady=5)
entry_grade = styled_entry(frame_inputs)
entry_grade.grid(row=2, column=1, pady=5)

# Button Frame
frame_buttons = tk.Frame(root, bg=BG_COLOR)
frame_buttons.pack(pady=10)

def styled_button(text, command):
    return tk.Button(frame_buttons, text=text, command=command,
                     bg=BTN_COLOR, fg=TEXT_COLOR,
                     activebackground=BTN_HOVER,
                     relief="flat", padx=10, pady=5)

styled_button("Add", add_student).grid(row=0, column=0, padx=5)
styled_button("Update", update_student).grid(row=0, column=1, padx=5)
styled_button("Delete", delete_student).grid(row=0, column=2, padx=5)
styled_button("Clear", clear_fields).grid(row=0, column=3, padx=5)

# Listbox Frame
frame_list = tk.Frame(root, bg=FRAME_COLOR)
frame_list.pack(padx=10, pady=10, fill="both", expand=True)

listbox = tk.Listbox(frame_list, bg="white", fg=TEXT_COLOR,
                     font=("Helvetica", 10), relief="flat")
listbox.pack(fill="both", expand=True, padx=10, pady=10)
listbox.bind("<<ListboxSelect>>", select_student)

# Load data
students = load_students()
refresh_list()

root.mainloop()