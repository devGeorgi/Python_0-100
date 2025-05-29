import json
import os 

# Created the user, admin and task class
class User:
    def __init__(self, name, email, level):
        self.name = name
        self.email = email
        self.level = level
    
    @staticmethod
    def from_dict(d):
        return User(d["name"], d["email"], d["level"])

    def to_dict(self):
        return {"name": self.name, "email": self.email, "level": self.level}

    def display(self):
        print(f"[USER] {self.name.title()} ({self.email})")

class Admin(User):
    def __init__(self, name, email, level):
        super().__init__(name, email, level)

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
users = [User.from_dict(u) for u in load_json_file("Chapter 18 (OOP Inheritance & Polymorphism in Python)/users.json")]
tasks = [Task.from_dict(u) for u in load_json_file("Chapter 18 (OOP Inheritance & Polymorphism in Python)/tasks.json")]

# Starting the main menu
ask = input(f"To which menu would you like to go?\n1. Task Manager\n2. User Manager\n3. Exit\n")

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

                with open("Chapter 18 (OOP Inheritance & Polymorphism in Python)/tasks.json", "w") as f:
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
                        with open("Chapter 18 (OOP Inheritance & Polymorphism in Python)/tasks.json", "w") as f:
                            json.dump([task.to_dict() for task in tasks], f)

            elif tmanager == "5":
                title = input("Enter the title of the task: ")
                for task in tasks:
                    if task.title == title:
                        tasks.remove(task)
                        print(f"Task {task.title} removed.")
                        with open("Chapter 18 (OOP Inheritance & Polymorphism in Python)/tasks.json", "w") as f:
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

                with open("Chapter 18 (OOP Inheritance & Polymorphism in Python)/users.json", "w") as f:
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










