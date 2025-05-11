# Write a program that:

# 1) Starts with an empty users dictionary

# 2) Asks the user to:

# Add 2 users (name, age, email)

# 3) Asks for a name to view that user’s profile

# 4) If user not found, show “User not found”
 
# 5) Prints all users in the end

# Created dictionary 
users = {}

# Asks for 2 users
name1, age1, email1 = input ("Enter name, age and email to the first user: ").split(" ")
name2, age2, email2 = input ("Enter name, age and email to the second user: ").split(" ")

# Adds the users to the dictionary
users[name1.lower()] = {"age": int(age1), "email": email1}
users[name2.lower()] = {"age": int(age2), "email": email2}

# Asks for a name to view the user profile
view = input ("Enter a name to view the user profile: ")

# Checks if the user exists
if view.lower() in users:
    info = users[view.lower()]
    print (f"{view.title()} is {info['age']} years old. Email: {info['email']}")
else:
    print ("User not found.")

# Prints all users
print("All users:")
for name, info in users.items() :
    print (f"{name.title()} is {info['age']} years old. Email: {info['email']}")
