import json 

users = {
    "alice": {"age": 25, "email": "alice@example.com"},
    "bob": {"age": 30, "email": "bob@example.com"}
}

with open("Chapter 12 (Saving & Loading Data with JSON)/users.json", "w") as f:
    json.dump(users, f)
