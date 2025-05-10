# Write a program that:

# 1) Creates a nested dictionary called students with 2 students, where each student has:

# "age"

# "grade"

# 2) Loops through the dictionary and prints:
# "Alice is 25 years old and scored 85"

# 3) Adds a new student "David" with age: 22, grade: 88

# 4) Prints the final dictionary

# Creating a nested dictionary called students
students = {
    "Alice": {"age": 20, "grade": 85},
    "Bob": {"age": 23, "grade": 92}
}

# Looping through the dictionary and printing details for Alice
for name, info in students.items():
    if name == "Alice":
        print(f"{name} is {info['age']} years old and scored {info['grade']}")

# Adding a new student "David" with age: 22, grade: 88
students["David"] = {"age": 22, "grade": 88}

# Printing the final dictionary
print(students)