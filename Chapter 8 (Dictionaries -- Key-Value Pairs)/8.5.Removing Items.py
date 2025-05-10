person = {
    "name": "Alice",
    "age": 25,
    "is_student": True
}

if "is_student" in person:
    print("is_student exists")

del person["is_student"]

print (person)                   # {'name': 'Alice', 'age': 25}

if "is_student" in person:
    print("is_student exists")