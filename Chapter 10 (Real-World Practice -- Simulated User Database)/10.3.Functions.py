users = {
    "alice": {"age": 25, "email": "alice@example.com"},
    "bob": {"age": 30, "email": "bob@example.com"}
}


def add_user(users, name, age, email):
    users[name.lower()] = {"age": age, "email": email}

def view_user(users, name):
    name = name.lower()
    if name in users:
        info = users[name]
        print(f"{name.title()} is {info['age']} years old. Email: {info['email']}")
    else:
        print("User not found.")

add_user(users, "Georgi", 22, "gogo@abv.bg")
view_user(users, "GEorgi")
view_user(users, "Alice")   
view_user(users, "Bob")
view_user(users, "Gogo")