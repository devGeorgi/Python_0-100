# Make A User Management System that:

# 1) Loads from users.json at startup

# 2) Lets you:

# Add a user

# View a user

# List all users

# Remove a user

# Save and Exit

# 3) Uses the User class (with .display(), .to_dict(), .from_dict())

# Functions:
# load_users() → returns a list of User objects

# save_users(users) → saves list of User objects to JSON

# add_user(users)

# view_user(users)

# list_users(users)

# remove_user(users)

# menu() → prints menu and gets choice


# Write the full class-based app using the structure above.
# Start simple — no need to validate input or catch errors (yet).
# Stick to the command line.

# Import necessary libraries
import json

# Define the User class
class user:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def display(self):
        print(f"Name: {self.name.title()}, Age: {self.age}, Email : {self.email}")

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "email": self.email
        }
    @classmethod
    def from_dict(cls, user_dict):
        return cls(
            name=user_dict["name"],
            age=user_dict["age"],
            email=user_dict["email"]
        )
    
# Load users from JSON file
with open("Chapter 15 (Full App with Classes + JSON + Menu)/users.json", "r") as f:
    data = json.load(f)
    users = [
        user.from_dict({**u, "name": u["name"].lower()})
        for u in data
    ]

# Function menu() to display the menu options
def menu():
    ask = input (f"What acction do you want to perform? (add/view/list/remove/exit): ")
    return ask

# Asks the user what action they want to perform
ask = menu()

# Loop until the user chooses to exit
while ask != "exit":
    if ask == "add":
        name = input("Enter name: ").lower()
        age = int(input("Enter age: "))
        email = input("Enter email: ")
        new_user = user(name, age, email)
        users.append(new_user)
        print(f"User {new_user.name} added successfully.")
        with open("Chapter 15 (Full App with Classes + JSON + Menu)/users.json", "w") as f:
            json.dump(
                [{**u.to_dict(), "name": u.name.lower()} for u in users], f
            )
    elif ask == "view":
        name = input("Enter name of user to view: ")
        for u in users:
            if u.name == name.lower():
                u.display()
                a = 1
        if a == 0:
            print("User not found.")
    elif ask == "list":
        for u in users :
            u.display()
    elif ask == "remove":
        name = input("Enter name of user to remove: ").lower()
        for u in users:
            if u.name == name:
                users.remove(u)
                print(f"User {u.name} removed successfully.")
                a = 1
                with open("Chapter 15 (Full App with Classes + JSON + Menu)/users.json", "w") as f:
                    json.dump([u.to_dict() for u in users], f)
        if a == 0:
            print("User not found.")
    elif ask == "exit":
        with open("Chapter 15 (Full App with Classes + JSON + Menu)/users.json", "w") as f:
            json.dump([u.to_dict() for u in users], f)
        print("Users saved. Exiting.")
    else: 
        print("Invalid action. Please try again.")
    a = 0
    ask = menu()