"""4. Adding Dictionary Items:

    In Python, you can add new key-value pairs to an existing dictionary using square brackets [] or the update() method.
    
    a. Adding an Item Using Square Brackets []:

    You can add a new key-value pair by assigning a value to a new key."""

student = {
    "name": "Ram",
    "age": 23
}

# Adding a new item
student["GPA"] = 3.45

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45}

"""Explanation:
- student["GPA"] creates a new key called "GPA".
- = 3.45 assigns a value to that key.
- Python adds the new key-value pair to the dictionary."""