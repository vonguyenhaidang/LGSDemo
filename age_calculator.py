import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# -------------------------
# Colors
# -------------------------
BG_COLOR = "#FDF6F0"      # soft peach
FRAME_COLOR = "#E0F7FA"   # light cyan
BTN_COLOR = "#FFD1DC"     # pastel pink
ENTRY_COLOR = "#FFF9C4"   # soft yellow
TEXT_COLOR = "#444444"

# -------------------------
# Function
# -------------------------
def calculate_age():
    try:
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        birth_date = datetime(year, month, day)
        today = datetime.today()

        age = today.year - birth_date.year

        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        result_label.config(text=f"🎉 Your Age: {age} years", fg="#6A5ACD")

    except:
        messagebox.showerror("Error", "Please enter a valid date!")

# -------------------------
# GUI
# -------------------------
root = tk.Tk()
root.title("🌸 Age Calculator")
root.geometry("350x300")
root.configure(bg=BG_COLOR)

# Title
title = tk.Label(root, text="Age Calculator",
                 font=("Helvetica", 16, "bold"),
                 bg=BG_COLOR, fg=TEXT_COLOR)
title.pack(pady=10)

# Frame
frame = tk.Frame(root, bg=FRAME_COLOR, padx=10, pady=10)
frame.pack(pady=10)

# Inputs
tk.Label(frame, text="Day", bg=FRAME_COLOR).grid(row=0, column=0, padx=5)
entry_day = tk.Entry(frame, bg=ENTRY_COLOR, width=5)
entry_day.grid(row=0, column=1)

tk.Label(frame, text="Month", bg=FRAME_COLOR).grid(row=1, column=0, padx=5)
entry_month = tk.Entry(frame, bg=ENTRY_COLOR, width=5)
entry_month.grid(row=1, column=1)

tk.Label(frame, text="Year", bg=FRAME_COLOR).grid(row=2, column=0, padx=5)
entry_year = tk.Entry(frame, bg=ENTRY_COLOR, width=8)
entry_year.grid(row=2, column=1)

# Button
btn = tk.Button(root, text="Calculate Age",
                bg=BTN_COLOR, fg=TEXT_COLOR,
                command=calculate_age,
                relief="flat", padx=10, pady=5)
btn.pack(pady=10)

# Result
result_label = tk.Label(root, text="",
                        font=("Helvetica", 12),
                        bg=BG_COLOR)
result_label.pack(pady=10)

root.mainloop()