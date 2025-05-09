# Write a Python program that:

# 1) Asks the user for their full name (with extra spaces and mixed case)

# 2) Removes the extra spaces

# 3) Converts it to title case (e.g., "john smith" → "John Smith")

# 4) Prints: "Hello, <Formatted Name>!"

name = input("Enter your name and last name with extra spaces on the ends and mixed case: ") # Get the name
name = name.strip()  # Remove extra spaces from both ends
name = name.lower()  # Convert to lowercase
name = name.title()  # Convert to title case
print (f"Hello, {name}!")  # Print the formatted name