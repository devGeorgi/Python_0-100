import json
import os
from models.task import Task

def load_tasks(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return []
    with open(path, "r") as f:
        data = json.load(f)
        return [Task.from_dict(t) for t in data]

def save_tasks(tasks, path):
    with open(path, "w") as f:
        json.dump([t.to_dict() for t in tasks], f)
