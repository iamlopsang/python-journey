"""Python Chapter 07 — Dictionaries

## Introduction to Dictionaries:

    A dictionary is a built-in Python data type used to store multiple items in key-value pairs.

    Each item in a dictionary contains two parts:
    - Key: Used to identify an item.
    - Value: The data associated with that key.
    Think of a real-world dictionary: you search for a word (key) to find its meaning (value)."""

##  Example of a Dictionary:

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45}

##  Understanding Key-Value Pairs:

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

"""Explanation:

    Key	       |    Value
   =========================
    name	   |    Ram
    age        |    23
    GPA        |    3.45

    For example, "name" is the key, and "Ram" is its value."""

"""Important Characteristics of Dictionaries:

    1. Ordered: Dictionaries maintain the order in which items are inserted.
    2. Changeable: You can add, update, and remove items.
    3. No duplicate keys: Each key must be unique. If you use the same key again, its value is replaced.
    4. Key-value pairs: Every item contains a key and a value.
    5. Different data types: Values can contain strings, integers, floats, lists, tuples, and even other dictionaries.
    6. Keys must be hashable: Strings, numbers, and tuples containing hashable elements can be keys. Lists and dictionaries cannot be keys."""

##  Duplicate Keys:

""" If you create a dictionary with duplicate keys, Python keeps the last assigned value. """

student = {
    "name": "Ram",
    "age": 23,
    "name": "Hari"
}

print(student)

## output:

{'name': 'Hari', 'age': 23}

"""Explanation:
- The key "name" appears twice.
- Initially, its value is "Ram".
- The second occurrence replaces "Ram" with "Hari"."""

##   Dictionary Syntax:

dictionary_name = {
    "key1": "value1",
    "key2": "value2",
    "key3": "value3"
}

"""
Explanation:

- Dictionaries use curly braces {}.
- Keys and values are separated by a colon :.
- Each key-value pair is separated by a comma ,.

## Note:
    A dictionary stores data in key-value pairs, making it useful when you want to identify and retrieve information using meaningful keys."""


"""2. Creating Dictionaries:

    In Python, there are several ways to create a dictionary. Let's learn them one by one."""

"""a. Creating a Dictionary Using Curly Braces {}:

    The most common way to create a dictionary is by using curly braces {} with key-value pairs."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45}

"""Explanation:
- "name", "age", and "GPA" are keys.
- "Ram", 23, and 3.45 are their corresponding values.
- Each key-value pair is separated by a comma."""

"""b. Creating an Empty Dictionary:

    You can create an empty dictionary using {}."""

student = {}

print(student)
print(type(student))

## output:

# {}
# <class 'dict'>

"""Explanation:
- {} creates an empty dictionary.
- type() confirms that the variable is a dictionary.

Note: {} creates an empty dictionary, not an empty set. To create an empty set, use set()."""

"""c. Creating a Dictionary Using dict():

    Python provides the built-in dict() constructor to create dictionaries."""

student = dict(name="Ram", age=23, GPA=3.45)

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45}

"""Explanation:
- dict() creates a dictionary.
- We provide the keys as keyword arguments.
- Python automatically converts them into string keys."""

"""d. Creating a Dictionary Using a List of Tuples:

    You can create a dictionary from a list of tuples using dict()."""

student = [
    ("name", "Ram"),
    ("age", 23),
    ("GPA", 3.45)
]

new_student = dict(student)

print(new_student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45}

"""Explanation:
- Each tuple contains two elements.
- The first element becomes the key.
- The second element becomes the value.
- dict() converts the list of tuples into a dictionary."""

"""e. Creating a Dictionary with Different Data Types:

    Dictionary values can contain different data types."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45,
    "subjects": ["Python", "SQL", "Excel"],
    "passed": True
}

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45, 'subjects': ['Python', 'SQL', 'Excel'], 'passed': True}

"""Explanation:

A dictionary can store:
- Strings
- Integers
- Floats
- Lists
- Tuples
- Boolean values
- Other dictionaries
This makes dictionaries useful for storing different types of related information together."""

"""3. Accessing Dictionary Items:
    In Python, you can access dictionary values using their keys.

    Unlike lists and tuples, dictionaries do not use numerical indexes to access their items. Instead, you use the key associated with the value."""

"""a. Accessing Values Using Square Brackets []:

    You can access a dictionary value by placing its key inside square brackets."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

print(student["name"])
print(student["age"])
print(student["GPA"])

## output:

# Ram
# 23
# 3.45

"""Explanation:
- student["name"] retrieves the value associated with "name".
- student["age"] retrieves the value associated with "age".
- student["GPA"] retrieves the value associated with "GPA"."""

"""b. Accessing Values Using Different Data Types:

    Dictionary values can contain lists, tuples, and other dictionaries. You can access them using their keys."""

student = {
    "name": "Ram",
    "subjects": ["Python", "SQL", "Excel"],
    "marks": (85, 90, 88)
}

print(student["subjects"])
print(student["marks"])

## output:

['Python', 'SQL', 'Excel']
(85, 90, 88)

"""Explanation:
- student["subjects"] retrieves the entire list.
- student["marks"] retrieves the entire tuple.

You can also access individual elements inside these values using their indexes."""

print(student["subjects"][0])
print(student["marks"][1])

## output:

# Python
# 90

"""Explanation:
- student["subjects"][0] accesses the first element of the list.
- student["marks"][1] accesses the second element of the tuple."""

"""c. Accessing a Dictionary Value Using a Variable:

    You can also store a key inside a variable and use that variable to access its corresponding value."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

key = "name"

print(student[key])

## output:

# Ram

"""Explanation:
- The variable key stores the string "name".
- student[key] uses the value stored in key to find the corresponding dictionary value."""

"""d. Accessing a Non-Existing Key:

    What happens if you try to access a key that does not exist?"""

student = {
    "name": "Ram",
    "age": 23
}

print(student["GPA"])

## output:

# KeyError: 'GPA'

"""Explanation:
- The dictionary does not contain the key "GPA".
- Python raises a KeyError.
- This means the requested key cannot be found in the dictionary."""

"""
    3.Accessing Items Using get():

    In Python, the get() method is used to access a value from a dictionary using its key.
    It works similarly to square brackets [], but there is one important difference: get() does not raise a KeyError when the key does not exist 
    
    Basic syntax:

        dictionary.get(key, default_value)

    - key: The key whose value you want to access.
    - default_value: An optional value returned if the key does not exist
    """
"""a. Using get() to Access Dictionary Values:"""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

print(student.get("name"))
print(student.get("age"))
print(student.get("GPA"))

## output:

# Ram
# 23
# 3.45

"""Explanation:
- student.get("name") returns "Ram".
- student.get("age") returns 23.
- student.get("GPA") returns 3.45."""

"""b. Accessing a Non-Existing Key Using get():

    If the requested key does not exist, get() returns None by default."""

student = {
    "name": "Ram",
    "age": 23
}

print(student.get("GPA"))

## output:

#   None

"""Explanation:
- The dictionary does not contain the "GPA" key.
- Instead of raising a KeyError, get() returns None.
- None represents the absence of a value."""

"""c. Using a Default Value with get():

    You can provide your own default value if the requested key does not exist."""

student = {
    "name": "Ram",
    "age": 23
}

print(student.get("GPA", "Not Available"))

## output:

#   Not Available

"""Explanation:
- Python searches for the "GPA" key.
- Since the key does not exist, it returns "Not Available".
- The default value is returned only when the key is missing."""

"""d. Difference Between [] and get():"""

student = {
    "name": "Ram",
    "age": 23
}

print(student["name"])
print(student.get("name"))

print(student.get("GPA"))
print(student.get("GPA", 0))

## output:

# Ram
# Ram
# None
# 0

"""If you try: get()"""

print(student["GPA"])

## output:

# KeyError: 'GPA'

"""Square Brackets []	                |   get()
===============================================================================
Accesses a value using its key.	        |   Accesses a value using its key.
Raises KeyError if the key is missing.	|   Returns None if the key is missing.
Cannot provide a default value.	        |   Allows a custom default value.
"""

"""e. Practical Example: Student Information:

    Imagine you are creating a student information system. Some students may not have all their information available."""

student = {
    "name": "Ram",
    "age": 23,
    "course": "BCA"
}

print("Name:", student.get("name"))
print("Age:", student.get("age"))
print("GPA:", student.get("GPA", "Not Available"))

## output:

"""
Name: Ram
Age: 23
GPA: Not Available"""

"""Explanation:
- The name and age are available in the dictionary.
- The GPA key does not exist.
- Therefore, Python displays "Not Available" instead of raising an error."""