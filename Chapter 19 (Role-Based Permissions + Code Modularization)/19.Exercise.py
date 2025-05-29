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
        return User(d["name"], d["email"], d["level"])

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

# Start the login and the whole app
ask = input(f"Login \n Username: ")