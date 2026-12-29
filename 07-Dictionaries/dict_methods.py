"""14. Dictionary Methods:

    Dictionary methods are built-in functions that help us add, update, access, and remove items from a dictionary."""

"""a. update():

    The update() method adds new key-value pairs or changes the values of existing keys."""

student = {
    "name": "Ram",
    "age": 23
}

# Adding a new key-value pair
student.update({"GPA": 3.45})

# Updating an existing value
student.update({"age": 24})

print(student)

## output:

{'name': 'Ram', 'age': 24, 'GPA': 3.45}

"""Explanation:
- "GPA": 3.45 is added because the key does not exist.
- "age": 24 replaces the previous age because the key already exists."""