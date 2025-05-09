# Write a Python program that:

# 1) Defines a function double_age(age) that returns twice the input age.

# 2) Asks the user for their age (as an integer).

# 3) Calls double_age() with the user's input and prints:
# "Twice your age is: <result>"

def double_age(age) : # Define a function that returns twice the input age
    return age * 2

age = int(input("age : ")) # Ask the age of the user

print (f"Twice your age is: {double_age(age)}") # Prints double the age of the user