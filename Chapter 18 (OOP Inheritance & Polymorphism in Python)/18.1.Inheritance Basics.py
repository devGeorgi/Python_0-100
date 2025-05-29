class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class Admin(User):
    def __init__(self, name, email, level):
        super().__init__(name, email)
        self.level = level
