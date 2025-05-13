# 1) Define a User class with to_dict() and from_dict() methods

# 2) Create 2 User objects and save them to users.json as a list of dicts

# 3) Load from users.json into a new list of User objects

# 4) Call .display() on each loaded object

# Importing the json module to handle JSON data
import json

# Creating the class User 
class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def display(self):
        print (f"Name : {self.name }, Age : {self.age}, Email : {self.email}")
        
    def to_dict(self):
        return {"name": self.name, "age": self.age, "email": self.email}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["age"], data["email"])

# Creating 2 users
georgi = User("Georgi", 22, "gogo@abv.bg")
ivan = User("Ivan", 25, "ivan@abv.bg")

users = [georgi, ivan]

# Saving the users to a JSON file
with open("Chapter 14 (Saving and Loading Objects with JSON (Classes + JSON))/users.json", "w") as f:
    json.dump([user.to_dict() for user in users], f)

# Loading the users from the JSON file
with open("Chapter 14 (Saving and Loading Objects with JSON (Classes + JSON))/users.json", "r") as f:
    data = json.load(f)
    users2 = [User.from_dict(u) for u in data]

# Displaying the loaded users
for user in users2:
    user.display()
