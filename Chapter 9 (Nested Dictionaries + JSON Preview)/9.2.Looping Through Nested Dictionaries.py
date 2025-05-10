students = {
    "Alice": {"age": 25, "grade": 85},
    "Bob": {"age": 23, "grade": 92},
    "Charlie": {"age": 24, "grade": 78}
}

for name, info in students.items():
    print(f"{name} is {info['age']} years old and scored {info['grade']}")
