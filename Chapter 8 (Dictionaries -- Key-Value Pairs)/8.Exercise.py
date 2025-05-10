# Write a program that:

# 1) Creates a dictionary called grades with 3 students and their numeric grades
# grades = {
#     "Alice": 85,
#     "Bob": 92,
#     "Charlie": 78
# }

# 2) Loops through the dictionary and prints:
# "Alice scored 85", etc.

# 3) Checks if "David" is in the dictionary. If not, add him with a score of 88.

# 4) Print the final dictionary.

# Creating a grades dictionary
grades = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78
}

# Looping through the dictionary and printing scores
for key in grades :
    print(f"{key} scored {grades[key]}")

# Checking if "David" is in the dictionary and adding him if not
if "David" not in grades:
    grades["David"] = 88

# Printing the final dictionary
print(grades)