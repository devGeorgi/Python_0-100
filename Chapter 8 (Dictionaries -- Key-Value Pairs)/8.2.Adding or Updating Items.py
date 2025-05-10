person = {
    "name": "Alice",
    "age": 25,
    "is_student": True
}

person["city"] = "New York"     # Adds new key
person["age"] = 26              # Updates existing key

print(person)                   # {'name': 'Alice', 'age': 26, 'is_student': True, 'city': 'New York'}
