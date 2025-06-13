import tkinter as tk
from tkinter import messagebox
import os

from services.user_service import load_users
from services.task_service import load_tasks, save_tasks
from models.task import Task

# Setup paths
script_dir = os.path.dirname(os.path.abspath(__file__))
users_path = os.path.join(script_dir, "data", "users.json")
tasks_path = os.path.join(script_dir, "data", "tasks.json")

all_users = load_users(users_path)

# Tasks GUI
def show_dashboard(user):
    dashboard = tk.Toplevel()
    dashboard.title(f"{user.name.title()}'s Task Dashboard")
    dashboard.geometry("600x600")
    dashboard.configure(bg="#f0f0f0")

    tk.Label(dashboard, text=f"Welcome, {user.name.title()}!", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

    canvas = tk.Canvas(dashboard, bg="#f0f0f0", highlightthickness=0)
    scrollbar = tk.Scrollbar(dashboard, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg="#ffffff", bd=2, relief="solid")

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=10)
    scrollbar.pack(side="right", fill="y")

    def refresh_tasks():
        for widget in scroll_frame.winfo_children():
            widget.destroy()

        tasks = load_tasks(tasks_path)
        user_tasks = [t for t in tasks if t.assigned_user.lower() == user.name.lower()]

        if not user_tasks:
            tk.Label(scroll_frame, text="You have no tasks.", font=("Arial", 12), bg="#ffffff").pack(pady=10)
        else:
            for t in user_tasks:
                task_frame = tk.Frame(scroll_frame, bg="#e9e9e9", pady=5, padx=5, bd=1, relief="solid")
                task_frame.pack(fill="x", pady=5, padx=5)

                status = "✓ Done" if t.status else "✗ In Progress"
                text = f"{t.title}\n{t.description}\nDue: {t.due_date} | {status}"

                tk.Label(task_frame, text=text, font=("Arial", 11), anchor="w", justify="left", bg="#e9e9e9").pack(side="left", fill="x", expand=True)

                if not t.status:
                    def mark_done_closure(task_obj=t): 
                        task_obj.status = True
                        save_tasks(tasks, tasks_path)
                        refresh_tasks()
                        messagebox.showinfo("Updated", f"Task '{task_obj.title}' marked as done.")

                    tk.Button(task_frame, text="Mark as Done", command=mark_done_closure, bg="#4CAF50", fg="white").pack(side="right", padx=5)

    refresh_tasks()

    add_frame = tk.Frame(dashboard, bg="#d9edf7", bd=2, relief="ridge", padx=10, pady=10)
    add_frame.pack(pady=20, fill="x", padx=20)

    tk.Label(add_frame, text="Add New Task", font=("Arial", 13, "bold"), bg="#d9edf7").grid(row=0, column=0, columnspan=2, pady=5)

    tk.Label(add_frame, text="Title:", bg="#d9edf7").grid(row=1, column=0, sticky="e")
    title_entry = tk.Entry(add_frame, width=40)
    title_entry.grid(row=1, column=1, padx=5, pady=2)

    tk.Label(add_frame, text="Description:", bg="#d9edf7").grid(row=2, column=0, sticky="e")
    desc_entry = tk.Entry(add_frame, width=40)
    desc_entry.grid(row=2, column=1, padx=5, pady=2)

    tk.Label(add_frame, text="Due Date:", bg="#d9edf7").grid(row=3, column=0, sticky="e")
    due_entry = tk.Entry(add_frame, width=40)
    due_entry.grid(row=3, column=1, padx=5, pady=2)

    def add_task():
        title = title_entry.get().strip()
        desc = desc_entry.get().strip()
        due = due_entry.get().strip()

        if not title or not desc or not due:
            messagebox.showerror("Error", "All fields are required.")
            return

        new_task = Task(title, desc, user.name, False, due)
        tasks = load_tasks(tasks_path)
        tasks.append(new_task)
        save_tasks(tasks, tasks_path)

        title_entry.delete(0, tk.END)
        desc_entry.delete(0, tk.END)
        due_entry.delete(0, tk.END)

        refresh_tasks()

    tk.Button(add_frame, text="Add Task", command=add_task, bg="#337ab7", fg="white", width=20).grid(row=4, column=0, columnspan=2, pady=10)


# Login GUI
root = tk.Tk()
root.title("Task Manager Login")
root.geometry("350x250")
root.configure(bg="#f5f5f5")

tk.Label(root, text="Username:", font=("Arial", 11), bg="#f5f5f5").pack(pady=5)
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Email:", font=("Arial", 11), bg="#f5f5f5").pack(pady=5)
email_entry = tk.Entry(root)
email_entry.pack()


def login():
    username = username_entry.get().strip().lower()
    email = email_entry.get().strip()

    user_obj = next(
        (u for u in all_users if u.name.lower() == username and u.email.lower() == email.lower()), None
    )

    if user_obj:
        show_dashboard(user_obj)
    else:
        messagebox.showerror("Error", "User not found or wrong email.")


tk.Button(root, text="Login", command=login, bg="blue", fg="white", width=20).pack(pady=20)

root.mainloop()
