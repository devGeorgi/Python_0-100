students = {
    "Alice": {"age": 25, "grade": 85},
    "Bob": {"age": 23, "grade": 92},
    "Charlie": {"age": 24, "grade": 78}
}

print(students["Bob"]["grade"])  # 92
print(students["Alice"])  # {'age': 25, 'grade': 85}
print(students) # {'Alice': {'age': 25, 'grade': 85}, 'Bob': {'age': 23, 'grade': 92}, 'Charlie': {'age': 24, 'grade': 78}}
