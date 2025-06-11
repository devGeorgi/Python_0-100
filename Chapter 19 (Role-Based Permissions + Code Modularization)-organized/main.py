from services.user_service import load_users, save_users
from services.task_service import load_tasks, save_tasks
from models.user import User
from models.task import Task
import os

# Determine the absolute path to the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Construct absolute paths for data files
users_file_path = os.path.join(script_dir, "data", "users.json")
tasks_file_path = os.path.join(script_dir, "data", "tasks.json")

# Load all data
all_users = load_users(users_file_path)
tasks = load_tasks(tasks_file_path)

# Separate users and admins based on the 'type' attribute
users = [u for u in all_users if u.type == 'user']
admins = [u for u in all_users if u.type == 'admin']

# Log in and start up of app
log = input("Login\nUsername: ").lower()

# Search for the logged user
current_user_obj = next((u for u in all_users if u.name.lower() == log), None)

if current_user_obj and current_user_obj.type == "admin":
    current_user = current_user_obj # Keep the object for admin operations
    print(f"Welcome Admin {current_user.name.title()}")

    while True:
        ask = input("1. Task Manager\n2. User Manager (includes Admins)\n3. Exit\n") # Simplified Admin Menu
        if ask == "3":
            break

        elif ask == "1": # Task Manager 
            while True:
                tmanager = input("1. Add Task\n2. View All\n3. Mark Done\n4. Delete Task\n5. Exit\n")
                if tmanager == "1":
                    title = input("Title: ")
                    desc = input("Description: ")
                    assign_to_username = input("Assign to (username): ").lower()
                    # Ensure user exists before assigning
                    if not any(u.name.lower() == assign_to_username for u in all_users):
                        print(f"User {assign_to_username} not found.")
                        continue
                    status = input("Done? True/False: ").lower() == "true"
                    due = input("Due Date: ")
                    tasks.append(Task(title, desc, assign_to_username, status, due))
                    save_tasks(tasks, tasks_file_path)
                elif tmanager == "2":
                    for t in tasks:
                        print(f"{t.title} is assigned to {t.assigned_user} and its {'compleated' if t.status else 'in progress'}")
                elif tmanager == "3":
                    tname = input("Task title: ")
                    task_found = False
                    for t in tasks:
                        if t.title == tname:
                            t.status = True
                            task_found = True
                            break
                    if task_found:
                        save_tasks(tasks, tasks_file_path)
                        print(f"Task '{tname}' marked as done.")
                    else:
                        print(f"Task '{tname}' not found.")
                elif tmanager == "4":
                    title_to_delete = input("Task to delete: ")
                    original_task_count = len(tasks)
                    tasks = [t for t in tasks if t.title != title_to_delete]
                    if len(tasks) < original_task_count:
                        save_tasks(tasks, tasks_file_path)
                        print(f"Task '{title_to_delete}' deleted.")
                    else:
                        print(f"Task '{title_to_delete}' not found.")
                elif tmanager == "5":
                    break

        elif ask == "2": # Users Manager
            while True:
                opt = input("1. Add User/Admin\n2. List All Users/Admins\n3. Delete User/Admin\n4. Exit\n")
                if opt == "1":
                    name = input("Name: ").lower()
                    email = input("Email: ")
                    user_type_input = input("Type (user/admin): ").lower()
                    # Prevent duplicate usernames
                    if any(u.name.lower() == name for u in all_users):
                        print(f"User with name '{name}' already exists.")
                        continue
                    new_user = User(name, email, user_type=user_type_input)
                    all_users.append(new_user)
                    save_users(all_users, users_file_path)
                    print(f"{user_type_input.title()} '{name}' added.")
                    # Update local lists
                    if new_user.type == 'user':
                        users.append(new_user)
                    elif new_user.type == 'admin':
                        admins.append(new_user)

                elif opt == "2":
                    print("--- All Users & Admins ---")
                    for u in all_users:
                        u.display()
                    print("------------------------")
                elif opt == "3":
                    name_to_delete = input("User/Admin name to delete: ").lower()
                    original_user_count = len(all_users)
                    all_users = [u for u in all_users if u.name.lower() != name_to_delete]
                    if len(all_users) < original_user_count:
                        save_users(all_users, users_file_path)
                        print(f"User/Admin '{name_to_delete}' deleted.")
                        # Update local lists
                        users = [u for u in all_users if u.type == 'user']
                        admins = [u for u in all_users if u.type == 'admin']
                    else:
                        print(f"User/Admin '{name_to_delete}' not found.")
                elif opt == "4":
                    break

elif current_user_obj and current_user_obj.type == "user":
    current_user = current_user_obj # Keep the object for user operations
    print(f"Welcome {current_user.name.title()}")

    while True:
        ask = input("1. My Tasks\n2. Add Task\n3. Mark task as done\n4. Exit\n")
        if ask == "4":
            break
        elif ask == "1":
            user_tasks_found = False
            for t in tasks:
                if t.assigned_user.lower() == current_user.name.lower():
                    print(f"{t.title} is {'compleated' if t.status else 'in progress'}")
                    user_tasks_found = True
            if not user_tasks_found:
                print("You have no tasks assigned.")
        elif ask == "2":
            title = input("Title: ")
            desc = input("Description: ")
            due = input("Due Date: ")
            tasks.append(Task(title, desc, current_user.name, False, due))
            save_tasks(tasks, tasks_file_path)
            print(f"Task '{title}' added and assigned to you.")
        elif ask == "3":
            tname = input("Task title: ")
            task_found = False
            for t in tasks:
                if t.title == tname and t.assigned_user == log:
                    t.status = True
                    task_found = True
                    break
            if task_found:
                save_tasks(tasks, tasks_file_path)
                print(f"Task '{tname}' marked as done.")
            else:
                print(f"Task '{tname}' not found.")


else:
    print("User not found or type is undefined.")
