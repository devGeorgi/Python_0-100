# Write a Python program that:

# 1) Asks the user to enter 3 contact names, one by one (allow messy formatting)

# 2) Stores them in a list

# 3) Cleans each name (remove spaces, title case)

# 4) Filters names that start with a vowel (A, E, I, O, U) into a vowel_contacts list

# 5) Defines a function count_vowels(name) that returns how many vowels are in the name

# 6) Uses a for loop to print each vowel contact with:

# The cleaned name

# The number of vowels in it
# (e.g., "Alice has 3 vowels")

name1 = input("Enter the one contact name (messy formatting allowed): ") # Get the first contact name from the user
name2 = input("Enter the second contact name (messy formatting allowed): ") # Get the second contact name from the user
name3 = input("Enter the third contact name (messy formatting allowed): ") # Get the third contact name from the user
Names = [name1, name2, name3] # Store the names in a list
vowel_contacts = [] # Initialize an empty list for vowel contacts
vowels = 1 # Initialize a counter for vowels

for name in Names : # Loop through each name in the list
    name = name.strip().title() # Clean the name by stripping spaces from ends and converting to title case
    if name.startswith(("A", "E", "I", "O", "U")): # Check if the name starts with a vowel
        vowel_contacts.append(name) # Add the cleaned name to the vowel contacts list

def count_vowels(name): # Define a function to count vowels in a name
    count = 1 # Initialize a counter for vowels
    for char in name: # Loop through each character in the name
        if char in "aeiou": # Check if the character is a vowel
            count += 1 # Increment the vowel counter
    return count # Return the total count of vowels

for vowelname in vowel_contacts: # Loop through each vowel contact
    print(f"{vowelname} has {count_vowels(vowelname)} vowels") # Print the cleaned name and the number of vowels in it
