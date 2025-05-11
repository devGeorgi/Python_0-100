# Created the dictionary users
users = {

}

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
        users[name.lower()] = age
        print(f"User {name} added.")
    elif ask == "2":
        name = input("Enter user name to view: ")
        if name.lower() in users:
            print(f"User {name.title()} is {users[name.lower()]} years old.")
        else:
            print(f"User {name.title()} not found.")
    elif ask == "3":
        print("List of all users:")
        for name, age in users.items():
            print(f"{name.title()}: {age} years old")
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