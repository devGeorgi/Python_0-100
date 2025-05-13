# Write code that:

# 1) Defines a User class with:

# name, age, email attributes

# 2) Adds a method .display() that prints:
# "Name: Alice | Age: 25 | Email: alice@example.com"

# 3) Creates 2 user objects and calls .display() on both

# Create a User class with name, age, and email attributes
class User:
    def __init__ (self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def display (self):
        print (f"Name: {self.name} | Age: {self.age} | Email: {self.email}")

# Create two user objects and call .display() on both
George = User("Georgi", 22, "gogo@abv.bg")
Adri = User("Adri", 22, "adri@abv.bg")
George.display()
Adri.display()