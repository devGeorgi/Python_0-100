import json

# To Save:
with open("users.json", "w") as f:
    json.dump([user.to_dict() for user in users], f)
    
# To Load:
with open("users.json", "r") as f:
    data = json.load(f)
    users = [User.from_dict(u) for u in data]
