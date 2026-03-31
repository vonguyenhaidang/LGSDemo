import tkinter as tk
from tkinter import filedialog, messagebox

# Function to save message to txt file
def save_message():
    message = text_input.get("1.0", tk.END).strip()
    
    if not message:
        messagebox.showwarning("Warning", "Please enter a message!")
        return
    
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    
    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(message)
        messagebox.showinfo("Success", "Message saved successfully!")

# Function to load message from txt file
def load_message():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )
    
    if file_path:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
        
        text_input.delete("1.0", tk.END)
        text_input.insert(tk.END, content)

# GUI setup
root = tk.Tk()
root.title("Simple Message Saver")
root.geometry("400x300")

# Text box
text_input = tk.Text(root, height=10, width=40)
text_input.pack(pady=10)

# Buttons
btn_save = tk.Button(root, text="Save Message", command=save_message)
btn_save.pack(pady=5)

btn_load = tk.Button(root, text="Load Message", command=load_message)
btn_load.pack(pady=5)

# Run app
root.mainloop()