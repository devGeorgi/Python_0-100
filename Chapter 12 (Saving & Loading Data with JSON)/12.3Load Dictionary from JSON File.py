import json 

with open("Chapter 12 (Saving & Loading Data with JSON)/users.json", "r") as f:
    users2 = json.load(f)

print (users2)