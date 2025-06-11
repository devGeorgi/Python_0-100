class Task:
    def __init__(self, title, description, user, status, due_date):
        self.title = title
        self.description = description
        self.assigned_user = user
        self.status = status
        self.due_date = due_date

    @staticmethod
    def from_dict(d):
        return Task(d["title"], d["description"], d["assigned_user"], d["status"], d["due_date"])

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "assigned_user": self.assigned_user,
            "status": self.status,
            "due_date": self.due_date
        }
