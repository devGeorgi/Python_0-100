class User:
    def __init__(self, name, email, user_type="user"):
        self.name = name
        self.email = email
        self.type = user_type  # 'user' or 'admin'

    @staticmethod
    def from_dict(d):
        user_type = d.get("type", "user")
        return User(d["name"], d["email"], user_type=user_type)

    def to_dict(self):
        return {
            "type": self.type,
            "name": self.name,
            "email": self.email
        }

    def display(self):
        if self.type == "admin":
            print(f"[ADMIN] {self.name.title()} ({self.email})")
        else:
            print(f"[USER] {self.name.title()} ({self.email})")
