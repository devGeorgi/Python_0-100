import tkinter as tk
from tkinter import messagebox

# Window setup
root = tk.Tk()
root.title("Task Manager Login")
root.geometry("300x200")

# Entry field for username
tk.Label(root, text="Username:").pack(pady=10)
username_entry = tk.Entry(root)
username_entry.pack()

# Login function
def login():
    username = username_entry.get().lower()
    if username == "adri":
        messagebox.showinfo("Login", f"Welcome, {username.title()}!")
        # Later: Show dashboard
    else:
        messagebox.showerror("Error", "User not found.")

# Login button
tk.Button(root, text="Login", command=login).pack(pady=20)

# Run app
root.mainloop()
