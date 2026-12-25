"""9. Getting Dictionary Values — values():

    In Python, the values() method is used to retrieve all the values from a dictionary.
    It returns a special dictionary view object containing all the dictionary values.

    Basic Syntax
        dictionary.values()"""

"""a. Using values() to Get All Dictionary Values:
"""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45,
    "course": "BCA"
}

print(student.values())

## output:

# dict_values(['Ram', 23, 3.45, 'BCA'])

""" Explanation:
- student.values() retrieves all the values.
- Python returns them inside a dict_values object.
- It retrieves values, not keys."""

""" Looping Through Dictionary Values:

    You can use a for loop to access each value individually."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45,
    "course": "BCA"
}

for value in student.values():
    print(value)

## output:

# Ram
# 23
# 3.45
# BCA

"""Explanation:
- student.values() provides all dictionary values.
- The for loop visits each value.
- The print() statement displays each value separately."""