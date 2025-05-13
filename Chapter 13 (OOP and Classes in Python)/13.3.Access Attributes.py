class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

user1 = User("Alice", 25, "alice@example.com")

print(user1.name)   # Alice
print(user1.age)    # 25    
print(user1.email)  # alice@example.com
