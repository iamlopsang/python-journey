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

""" b. Looping Through Dictionary Values:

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

"""c. Converting Dictionary Values into a List:

    You can convert the dict_values object into a list using list()."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

values_list = list(student.values())

print(values_list)
print(type(values_list))

## output:

# ['Ram', 23, 3.45]
# <class 'list'>

"""Explanation:
- student.values() retrieves all dictionary values.
- list() converts the returned view object into a list.
- type() confirms that the result is a list."""

"""d. Dictionary Values View Is Dynamic:

    The values() method returns a dynamic view.
    This means the view automatically reflects changes made to the original dictionary."""

student = {
    "name": "Ram",
    "age": 23
}

values = student.values()

print(values)

# Adding a new item
student["GPA"] = 3.45

print(values)

# Changing an existing value
student["age"] = 25

print(values)

## output:

# dict_values(['Ram', 23])
# dict_values(['Ram', 23, 3.45])
# dict_values(['Ram', 25, 3.45])

"""Explanation:
- Initially, the view contains "Ram" and 23.
- Adding "GPA" adds 3.45 to the view.
- Changing the age from 23 to 25 is also reflected.
- The view always reflects the current values of the original dictionary."""

"""e. Checking Whether a Value Exists:

    You can combine values() with the in operator to check whether a particular value exists."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

print("Ram" in student.values())
print("Sita" in student.values())

## output:

True
False

"""Explanation:
- "Ram" in student.values() checks whether "Ram" exists among the values.
- "Sita" in student.values() checks whether "Sita" exists.
- Python returns True or False depending on the result."""

"""10. Getting Key-Value Pairs — items():

    In Python, the items() method is used to retrieve all the key-value pairs from a dictionary.

    It returns a special dictionary view object containing each key and its corresponding value as a tuple.
    
      Basic Syntax
            dictionary.items()"""

"""a. Using items() to Get All Key-Value Pairs:"""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45,
    "course": "BCA"
}

print(student.items())

## output:

# dict_items([('name', 'Ram'), ('age', 23), ('GPA', 3.45), ('course', 'BCA')])

"""Explanation:
- student.items() retrieves all key-value pairs.
- Python returns them inside a dict_items object.
- Each key-value pair is represented as a tuple.
- The first element is the key, and the second element is its value."""

"""b. Looping Through Dictionary Items:

    You can use a for loop to access both keys and values simultaneously."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

for key, value in student.items():
    print(key, value)

## output:

# name Ram
# age 23
# GPA 3.45

"""Explanation:
- student.items() provides all key-value pairs.
- key stores the current key.
- value stores its corresponding value.
- Python automatically unpacks each tuple into these two variables."""

"""c. Accessing Keys and Values Separately:

    You can use items() to display keys and values with descriptive labels."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

for key, value in student.items():
    print("Key:", key)
    print("Value:", value)
    print()

## output:

# Key: name
# Value: Ram

# Key: age
# Value: 23

# Key: GPA
# Value: 3.45

"""Explanation:
- The loop retrieves one key-value pair at a time.
- key contains the dictionary key.
- value contains the corresponding value.
- print() displays them separately."""

"""d. Converting Dictionary Items into a List:

    You can convert the dict_items object into a list using list()."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

items_list = list(student.items())

print(items_list)
print(type(items_list))

## output:

# [('name', 'Ram'), ('age', 23), ('GPA', 3.45)]
# <class 'list'>

"""Explanation:
- student.items() retrieves all key-value pairs.
- list() converts the returned view object into a list.
- Each dictionary item remains a tuple inside the list."""

"""e. Dictionary Items View Is Dynamic:

    Like keys() and values(), the items() method returns a dynamic view.
    It reflects changes made to the original dictionary."""

student = {
    "name": "Ram",
    "age": 23
}

items = student.items()

print(items)

# Adding a new item
student["GPA"] = 3.45

print(items)

# Changing an existing value
student["age"] = 25

print(items)

## output:

# dict_items([('name', 'Ram'), ('age', 23)])
# dict_items([('name', 'Ram'), ('age', 23), ('GPA', 3.45)])
# dict_items([('name', 'Ram'), ('age', 25), ('GPA', 3.45)])

"""Explanation:
- Initially, the view contains two key-value pairs.
- Adding "GPA" introduces another pair.
- Changing the age updates its corresponding value.
- The existing items view reflects these changes automatically."""

"""Difference Between keys(), values(), and items():

    These three methods are important when working with dictionaries.

    Method	    |   Returns	                        |   Example
    ==============================================================================================
    keys()	    |   All dictionary keys	            |   dict_keys(['name', 'age'])
    values()	|   All dictionary values	        |   dict_values(['Ram', 23])
    items()	    |   All key-value pairs as tuples	|   dict_items([('name', 'Ram'), ('age', 23)])"""

"""11. Looping Through Dictionaries:

    In Python, you can use loops to access dictionary keys, values, or both key-value pairs.
    The for loop is commonly used when working with dictionaries.
    """

"""a. Looping Through Dictionary Keys:

    When you use a for loop directly on a dictionary, Python automatically retrieves its keys."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

for key in student:
    print(key)

## output:

# name
# age
# GPA

"""Explanation:
- for key in student: loops through the dictionary.
- Python automatically retrieves each key.
- The print() statement displays each key separately."""

"""You can also write the same code using keys():"""

for key in student.keys():
    print(key)

"""b. Looping Through Dictionary Values:

    You can use the values() method to loop through all dictionary values."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

for value in student.values():
    print(value)

## output:

# Ram
# 23
# 3.45

"""Explanation:
- student.values() retrieves all dictionary values.
- The for loop accesses each value individually.
- The print() statement displays each value."""

"""c. Looping Through Both Keys and Values:

    You can use the items() method to access both keys and their corresponding values simultaneously."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

for key, value in student.items():
    print(key, ":", value)

## output:

# name : Ram
# age : 23
# GPA : 3.45

"""Explanation:
- student.items() retrieves key-value pairs as tuples.
- key stores the current key.
- value stores its corresponding value.
- Python automatically unpacks each tuple into the two variables."""

"""d. Looping Through a Dictionary Using if-else:

    You can combine dictionary loops with conditional statements to filter information.
    For example, let's display only students who scored above 80."""

students = {
    "Ram": 85,
    "Sita": 75,
    "Hari": 90,
    "Gita": 65
}

for name, marks in students.items():
    if marks > 80:
        print(name, marks)

## output:

# Ram 85
# Hari 90

"""Explanation:
- students.items() retrieves each student's name and marks.
- name stores the student's name.
- marks stores their score.
- if marks > 80 checks whether the score is greater than 80.
- Only students satisfying the condition are displayed."""

"""e. Looping Through a Nested Dictionary:

    A nested dictionary contains another dictionary as its value.
    You can use nested for loops to access its information."""

students = {
    "student1": {
        "name": "Ram",
        "age": 23
    },
    "student2": {
        "name": "Sita",
        "age": 22
    }
}

for student_id, details in students.items():
    print(student_id)

    for key, value in details.items():
        print(key, ":", value)

## output:

# student1
# name : Ram
# age : 23
# student2
# name : Sita
# age : 22

"""Explanation:
- The outer loop accesses each student ID and its nested dictionary.
- student_id stores "student1" or "student2".
- details stores the corresponding inner dictionary.
- The inner loop accesses the keys and values inside that dictionary.
- Both loops work together to display all student information."""

"""f. Looping Through a Dictionary Using for and range():

    You can also use range() and len() to loop through dictionary items by converting them into a list."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

keys = list(student.keys())

for i in range(len(keys)):
    print(keys[i], ":", student[keys[i]])

## output:

# name : Ram
# age : 23
# GPA : 3.45

"""Explanation:
- student.keys() retrieves all dictionary keys.
- list() converts those keys into a list.
- len(keys) calculates the number of keys.
- range() generates index numbers.
- keys[i] accesses each key using its index.
- student[keys[i]] retrieves the corresponding value.
This approach works, but items() is generally simpler when you need both keys and values."""

"""Easy to remember:

    Method	                                |   What it accesses
    =====================================================================
    for key in dictionary:	                |   Keys
    for key in dictionary.keys():	        |   Keys
    for value in dictionary.values():	    |   Values
    for key, value in dictionary.items():	|   Keys and values
    Nested for loops	                    |   Nested dictionary data"""

