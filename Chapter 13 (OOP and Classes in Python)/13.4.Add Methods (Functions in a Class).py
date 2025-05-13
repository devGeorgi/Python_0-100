class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def greet(self):
        print(f"Hi, I'm {self.name} and I'm {self.age} years old.")

user1 = User("Alice", 25, "alice@example.com")

user1.greet()  # Hi, I’m Alice and I’m 25 years old.
