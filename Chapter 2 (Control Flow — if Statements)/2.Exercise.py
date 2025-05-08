# Write a Python program that:

# 1) Asks the user for their age.

# 2) Prints:

# "You're a child" if age < 13

# "You're a teenager" if age is between 13 and 17

# "You're an adult" if age is 18 or above

age = int(input("age : ")) # Get the age

if age > 17 : # 18 or above
    print("You're an adult")
elif age > 12 : # 13 to 17
    print("You're a teenager")
else : # 12 or below
    print("You're a child")