class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        print(f"[USER] {self.name.title()} ({self.email})")

class Admin(User):
    def __init__(self, name, email, level):
        super().__init__(name, email)
        self.level = level

    def display(self):
        print(f"[ADMIN] {self.name.title()} ({self.email})")

u = User("bob", "bob@mail.com")
a = Admin("alice", "alice@mail.com", "super")

u.display()  # → Bob (bob@mail.com)
a.display()  # → [ADMIN] Alice (alice@mail.com)
