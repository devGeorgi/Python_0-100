import json
import os
from models.user import User

def load_users(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return []
    with open(path, "r") as f:
        data = json.load(f)
        return [User.from_dict(u) for u in data]

def save_users(users, path):
    with open(path, "w") as f:
        json.dump([u.to_dict() for u in users], f)
