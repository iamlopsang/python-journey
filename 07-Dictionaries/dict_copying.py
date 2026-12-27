"""12. Copying Dictionaries:

    In Python, copying a dictionary means creating another dictionary with the same key-value pairs.
    There are different ways to copy dictionaries, but it is important to understand the difference between assignment and copying."""

"""a. Assigning a Dictionary to Another Variable:

    You might think assigning an existing dictionary to another variable creates a copy. However, it does not."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

# Assigning the dictionary
new_student = student

# Changing the new dictionary
new_student["age"] = 25

print("Original:", student)
print("New:", new_student)

## output:

# Original: {'name': 'Ram', 'age': 25, 'GPA': 3.45}
# New: {'name': 'Ram', 'age': 25, 'GPA': 3.45}

"""Explanation:
- new_student = student does not create a new dictionary.
- Both variables refer to the same dictionary in memory.
- Changing the dictionary through new_student also affects student.

    Important: Assignment creates another reference to the same dictionary, not an independent copy."""

"""b. Copying a Dictionary Using copy():

    The copy() method creates a separate, shallow copy of an existing dictionary."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

# Creating a copy
new_student = student.copy()

# Changing the copied dictionary
new_student["age"] = 25

print("Original:", student)
print("Copied:", new_student)

## output:

# Original: {'name': 'Ram', 'age': 23, 'GPA': 3.45}
# Copied: {'name': 'Ram', 'age': 25, 'GPA': 3.45}

"""Explanation:
- student.copy() creates a separate dictionary.
- new_student contains the same key-value pairs initially.
- Changing the copied dictionary does not change the original dictionary's top-level values."""

"""c. Copying a Dictionary Using dict():

    You can also create a shallow copy using the built-in dict() constructor."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

# Creating a copy using dict()
new_student = dict(student)

new_student["age"] = 25

print("Original:", student)
print("Copied:", new_student)

## output:

# Original: {'name': 'Ram', 'age': 23, 'GPA': 3.45}
# Copied: {'name': 'Ram', 'age': 25, 'GPA': 3.45}

"""Explanation:
- dict(student) creates a new dictionary containing the same items.
- Changes to its top-level values do not affect the original dictionary."""

"""d. Understanding Shallow Copy:

    Both copy() and dict() create shallow copies.
    A shallow copy creates a new outer dictionary, but nested mutable objects, 
    such as lists and dictionaries, are still shared between the original and copied dictionaries."""

student = {
    "name": "Ram",
    "subjects": ["Python", "SQL"]
}

# Creating a shallow copy
new_student = student.copy()

# Changing the nested list
new_student["subjects"].append("Excel")

print("Original:", student)
print("Copied:", new_student)

## output:

# Original: {'name': 'Ram', 'subjects': ['Python', 'SQL', 'Excel']}
# Copied: {'name': 'Ram', 'subjects': ['Python', 'SQL', 'Excel']}

"""Explanation:
- student.copy() creates a new outer dictionary.
- However, both dictionaries refer to the same nested subjects list.
- When we add "Excel" through new_student, the original dictionary also reflects that change.

Note to remember:
    This happens because the nested list is shared."""

"""e. Understanding Deep Copy:

    A deep copy creates an independent copy of the dictionary, including its nested mutable objects.
    Python provides the deepcopy() function through the copy module."""

import copy

student = {
    "name": "Ram",
    "subjects": ["Python", "SQL"]
}

# Creating a deep copy
new_student = copy.deepcopy(student)

# Changing the nested list
new_student["subjects"].append("Excel")

print("Original:", student)
print("Copied:", new_student)

## output:

# Original: {'name': 'Ram', 'subjects': ['Python', 'SQL']}
# Copied: {'name': 'Ram', 'subjects': ['Python', 'SQL', 'Excel']}

"""Explanation:
- import copy imports Python's copy module.
- copy.deepcopy(student) creates an independent copy, including the nested list.
- Adding "Excel" to the copied list does not affect the original list."""

"""f. Difference Between Assignment, Shallow Copy, and Deep Copy:

    Method	        |  Creates a new outer dictionary?	|   Copies nested mutable objects independently?
    ====================================================================================================
    Assignment =    |	No	                            |   No
    copy()	        |  Yes	                            |   No
    dict()	        |  Yes	                            |   No
    copy.deepcopy()	|   Yes	                            |   Yes
    
    """

"""Easy to remeber:

- Assignment (=): Creates another reference to the same dictionary.
- copy(): Creates a shallow copy.
- dict(): Also creates a shallow copy.
- copy.deepcopy(): Creates an independent copy, including nested mutable objects."""