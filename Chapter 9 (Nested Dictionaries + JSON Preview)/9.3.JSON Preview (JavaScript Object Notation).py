# JSON is a common data format

# Looks almost identical to Python dictionaries

# Used in APIs, file storage, web data, etc.

# Here’s what JSON looks like:

# {
#   "Alice": {"age": 25, "grade": 85},
#   "Bob": {"age": 23, "grade": 92}
# }

# In Python, you can work with JSON using json module:

import json

students = {
    "Alice": {"age": 25, "grade": 85},
    "Bob": {"age": 23, "grade": 92},
    "Charlie": {"age": 24, "grade": 78}
}

# Convert dictionary to JSON string
json_str = json.dumps(students)

# Convert JSON string back to dictionary
students_dict = json.loads(json_str)

# We'll explore this later in detail — for now, focus on nested dictionaries.
