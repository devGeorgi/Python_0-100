import json
import os 

# Created the user, admin and task class
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    
    @staticmethod
    def from_dict(d):
        return User(d["name"], d["email"])

    def to_dict(self):
        return {"name": self.name, "email": self.email}

    def display(self):
        print(f"[USER] {self.name.title()} ({self.email})")

class Admin(User):
    def __init__(self, name, email, level):
        super().__init__(name, email)
        self.level = level

    @staticmethod
    def from_dict(d):
        return Admin(d["name"], d["email"], d["level"])

    def to_dict(self):
        return {"name": self.name, "email": self.email, "level": self.level}

    def display(self):
        print(f"[ADMIN] {self.name.title()} ({self.email}) {self.level}")
    
class Task():
    def __init__(self, title, description, user, status, date):
        self.title = title
        self.description = description
        self.assigned_user = user
        self.status = status
        self.due_date = date

    @staticmethod
    def from_dict(d):
        return Task(d["title"], d["description"], d["assigned_user"], d["status"], d["due_date"])

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "assigned_user": self.assigned_user,
            "status": self.status,
            "due_date": self.due_date
        }
    
# Function to load JSON files
def load_json_file(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return []
    with open(path, "r") as f:
        return json.load(f)
    
# Load users and tasks
users = [User.from_dict(u) for u in load_json_file("Chapter 19 (Role-Based Permissions + Code Modularization)/users.json")]
tasks = [Task.from_dict(u) for u in load_json_file("Chapter 19 (Role-Based Permissions + Code Modularization)/tasks.json")]
admins = [Admin.from_dict(u) for u in load_json_file("Chapter 19 (Role-Based Permissions + Code Modularization)/admins.json")]

# Start the login and the app
log = input(f"Login \nUsername: ").lower()

if log in [admin.name.lower() for admin in admins]:
    ask = input(f"To which menu would you like to go?\n1. Task Manager\n2. User Manager\n3. Admin Manager\n4.Exit\n")
    while ask != "4":
        print(f"Application Menu")

        if ask == "1":
            print("Task Manager")
            tmanager = input(f"To which menu would you like to go?\n1. Add Task\n2. View all tasks\n3. View your tasks\n4. Mark task as complete\n5. Remove a task\n6. Exit\n")

            while tmanager != "6":
                if tmanager == "1":
                    title = input("Enter the title of the task: ")
                    description = input("Enter the description of the task: ")
                    user = input("Enter the name of the user: ").lower()
                    status = input("Enter the status of the task: True/False: ").lower() == "true"
                    date = input("Enter the due date of the task: ")
                    new_task = Task(title, description, user, status, date)
                    tasks.append(new_task)

                    with open("Chapter 19 (Role-Based Permissions + Code Modularization)/tasks.json", "w") as f:
                        json.dump([task.to_dict() for task in tasks], f)

                elif tmanager == "2":
                    for task in tasks:
                        print(f"Title: {task.title} Description: {task.description} Assigned User: {task.assigned_user.title()} Status: {task.status} Due Date: {task.due_date}\n")
                elif tmanager == "3":
                    user = input("Enter the name of the user: ").lower()
                    for task in tasks:
                        if task.assigned_user == user:
                            print(f"Title: {task.title} Description: {task.description} Assigned User: {task.assigned_user} Status: {task.status} Due Date: {task.due_date}\n")
                elif tmanager == "4":
                    title = input("Enter the title of the task: ")
                    for task in tasks:
                        if task.title == title:
                            task.status = True
                            print(f"Task {task.title} marked as complete.")
                            with open("Chapter 19 (Role-Based Permissions + Code Modularization)/tasks.json", "w") as f:
                                json.dump([task.to_dict() for task in tasks], f)

                elif tmanager == "5":
                    title = input("Enter the title of the task: ")
                    for task in tasks:
                        if task.title == title:
                            tasks.remove(task)
                            print(f"Task {task.title} removed.")
                            with open("Chapter 19 (Role-Based Permissions + Code Modularization)/tasks.json", "w") as f:
                                json.dump([task.to_dict() for task in tasks], f)
                            break
                elif tmanager == "6":
                    print("Exiting...")
                    break
                else:
                    print("Invalid option. Please try again.")

                tmanager = input(f"To which menu would you like to go?\n1. Add Task\n2. View all tasks\n3. View your tasks\n4. Mark task as complete\n5. Remove a task\n6. Exit\n")

        elif ask == "2":
            print("User Manager")
            umanager = input(f"To which menu would you like to go?\n1. Add User\n2. List Users\n3. Delete User\n4. Exit\n")

            while umanager != "4":  # Fixed exit condition
                if umanager == "1":
                    uname = input("Enter the name of the user: ").lower()
                    uemail = input("Enter the email of the user: ")
                    new_user = User(uname, uemail)
                    users.append(new_user)

                    with open("Chapter 19 (Role-Based Permissions + Code Modularization)/users.json", "w") as f:
                        json.dump([user.to_dict() for user in users], f)

                elif umanager == "2":
                    print("List Users")
                    for user in users:
                        uname = user.name
                        print(f"Name: {uname.title()}")

                elif umanager == "3":
                    uname = input("Which user do you want to delete? ").lower()
                    users = [user for user in users if user.name != uname]
                    with open("Chapter 19 (Role-Based Permissions + Code Modularization)/users.json", "w") as f:
                        json.dump([user.to_dict() for user in users], f)

                elif umanager == "4":
                    print("Exiting...")
                    break

                else:
                    print("Invalid option. Please try again.")

                umanager = input(f"To which menu would you like to go?\n1. Add User\n2. List Users\n3. Delete User\n4. Exit\n")

        elif ask == "3":
            print("Admin Manager")
            umanager = input(f"To which menu would you like to go?\n1. Add Admin\n2. List Admins\n3. Delete Admin\n4. Exit\n")

            while umanager != "4":
                if umanager == "1":
                    print("Add Admin")
                    uname = input("Enter the name of the admin: ").lower()
                    uemail = input("Enter the email of the admin: ")
                    ulevel = input("Enter the users level: ").lower()
                    new_user = User(uname, uemail, ulevel)
                    users.append(new_user)

                    with open("Chapter 19 (Role-Based Permissions + Code Modularization)/admins.json", "w") as f:
                        json.dump([user.to_dict() for user in users], f)

                elif umanager == "2":
                    print ("List Admins")
                    for admin in admins:
                        print(f"Name: {admin.name.title()}")

                elif umanager == "3":
                    dadmin = input("Which admin do you want to delete? ").lower()
                    admins = [admin for admin in admins if admin.name != dadmin]
                    with open("Chapter 19 (Role-Based Permissions + Code Modularization)/admins.json", "w") as f:
                        json.dump([admin.to_dict() for admin in admins], f)

                elif umanager == "4":
                    print("Exiting...")
                    break

                else:
                    print("Invalid option. Please try again.")

                umanager = input(f"To which menu would you like to go?\n1. Add Admin\n2. List Admins\n3. Delete Admin\n4. Exit\n")

        elif ask == "4":
            print("Exiting...")

        else:
            print("Invalid option. Please try again.")

        ask = input(f"To which menu would you like to go?\n1. Task Manager\n2. User Manager\n3. Admin Manager\n4. Exit\n")

if log in [user.name.lower() for user in users]: 
    ask = input(f"To which menu would you like to go?\n1. Task Manager\n2. User Manager\n3.Exit\n")
    while ask != "3":
        print(f"Application Menu")

        if ask == "1":
            print("Task Manager")
            tmanager = input(f"To which menu would you like to go?\n1. Add Task\n2. View all tasks\n3. View your taksks\n4. Mark task as complete\n5. Remove a task\n6. Exit\n")

            while tmanager != "6":
                if tmanager == "1":
                    title = input("Enter the title of the task: ")
                    description = input("Enter the description of the task: ")
                    user = input("Enter the name of the user: ").lower()
                    status = input("Enter the status of the task: True/False: ")
                    if status.lower() == "true":
                        status = True
                    elif status.lower() == "false":
                        status = False
                    date = input("Enter the due date of the task: ")
                    new_task = Task(title, description, user, status, date)
                    tasks.append(new_task)

                    with open("Chapter 19 (Role-Based Permissions + Code Modularization)/tasks.json", "w") as f:
                        json.dump([task.to_dict() for task in tasks], f)

                elif tmanager == "2":
                    for task in tasks:
                        print(f"Title: {task.title} Description: {task.description} Assigned User: {task.assigned_user.title()} Status: {task.status} Due Date: {task.due_date}\n")
                elif tmanager == "3":
                    user = input("Enter the name of the user: ").lower()
                    for task in tasks:
                        if task.assigned_user == user:
                            print(f"Title: {task.title} Description: {task.description} Assigned User: {task.assigned_user} Status: {task.status} Due Date: {task.due_date}\n")
                elif tmanager == "4":
                    title = input("Enter the title of the task: ")
                    for task in tasks:
                        if task.title == title:
                            task.status = True
                            print(f"Task {task.title} marked as complete.")
                            with open("Chapter 19 (Role-Based Permissions + Code Modularization)/tasks.json", "w") as f:
                                json.dump([task.to_dict() for task in tasks], f)

                elif tmanager == "5":
                    title = input("Enter the title of the task: ")
                    for task in tasks:
                        if task.title == title:
                            tasks.remove(task)
                            print(f"Task {task.title} removed.")
                            with open("Chapter 19 (Role-Based Permissions + Code Modularization)/tasks.json", "w") as f:
                                json.dump([task.to_dict() for task in tasks], f)
                            break
                elif tmanager == "6":
                    print("Exiting...")
                    break
                else:
                    print("Invalid option. Please try again.")

                tmanager = input(f"To which menu would you like to go?\n1. Add Task\n2. View all tasks\n3. View your taksks\n4. Mark task as complete\n5. Remove a task\n6. Exit\n")

        elif ask == "2":
            print("User Manager")
            umanager = input(f"To which menu would you like to go?\n1. Add User\n2. List Users\n3. Exit\n")

            while umanager != "3":
                if umanager == "1":
                    print("Add User")
                    uname = input("Enter the name of the user: ").lower()
                    uemail = input("Enter the email of the user: ")
                    ulevel = input("Enter the users level: ").lower()
                    new_user = User(uname, uemail, ulevel)
                    users.append(new_user)

                    with open("Chapter 19 (Role-Based Permissions + Code Modularization)/users.json", "w") as f:
                        json.dump([user.to_dict() for user in users], f)

                elif umanager == "2":
                    print("List Users")
                    for user in users:
                        uname = user.name
                        print(f"Name: {uname.title()}")

                elif umanager == "3":
                    print("Exiting...")
                    break

                else:
                    print("Invalid option. Please try again.")

                umanager = input(f"To which menu would you like to go?\n1. Add User\n2. List Users\n3. Exit\n")    

        elif ask == "3":
            print("Exiting...")

        else:
            print("Invalid option. Please try again.")

        ask = input(f"To which menu would you like to go?\n1. Task Manager\n2. User Manager\n3. Exit\n")

else:
    print("Wrong Username")