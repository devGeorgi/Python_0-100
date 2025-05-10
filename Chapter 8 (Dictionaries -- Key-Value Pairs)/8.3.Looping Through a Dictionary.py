person = {
    "name": "Alice",
    "age": 25,
    "is_student": True
}

person["city"] = "New York"     # Adds new key
person["age"] = 26              # Updates existing key

for key in person:
    print(key, "→", person[key])

#or this :

for key, value in person.items():
    print(f"{key}: {value}")

