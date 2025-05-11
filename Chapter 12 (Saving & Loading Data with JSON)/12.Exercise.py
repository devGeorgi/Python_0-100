# Modify your 11.Exercise program so it:
# 1) Loads users from users.json at startup (if it exists)

# 2) Saves the users dictionary to users.json after:

# Adding a user

# Removing a user

# 3) Does not lose user data when restarted

import json
import os

# Loads the JSON file if it exists, otherwise start with empty dict
users_file = "Chapter 12 (Saving & Loading Data with JSON)/users.json"
if os.path.exists(users_file):
    with open(users_file, "r") as f:
        users = json.load(f)
else:
    users = {}

# Creates a function to ask the user for an action
def ask_user() :
    print ("\nPlease choose an action: ")
    print ("1. Add User")
    print ("2. View User")
    print ("3. List All Users")
    print ("4. Remove User")
    ask = input ("5. Exit\n")
    return ask

# Asks the user for an action
ask = ask_user()

# Loop until the user chooses to exit
while ask != "5":
    if ask == "1":
        name = input("Enter user name: ")
        age = input("Enter user age: ")
        email = input("Enter user email: ")
        users[name.lower()] = {"age" : age, "email" : email}
        print(f"User {name} added.")
    elif ask == "2":
        name = input("Enter user name to view: ")
        if name.lower() in users:
            user = users[name.lower()]
            print(f"User {name.title()} is {user['age']} years old. Email : {user['email']}")
        else:
            print(f"User {name.title()} not found.")
    elif ask == "3":
        print("List of all users:")
        for uname, user in users.items():
            print(f"{uname.title()}: {user['age']} years old. Email : {user['email']}")
    elif ask == "4":
        name = input("Enter user name to remove: ")
        if name.lower() in users:
            del users[name.lower()]
            print(f"User {name.title()} removed.")
        else:
            print(f"User {name.title()} not found.")
    elif ask == "5":
        print("Exiting the program.")
        break
    else:
        print("Invalid option. Please try again.")

    # Asks the user for an action again
    ask = ask_user()

# Saves the updated users dictionary to the JSON file
with open("Chapter 12 (Saving & Loading Data with JSON)/users.json", "w") as f:
    json.dump(users, f)