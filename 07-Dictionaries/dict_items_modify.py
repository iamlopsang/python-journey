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

"""b. Adding Multiple Items Using update():

    The update() method allows you to add multiple key-value pairs to an existing dictionary."""

student = {
    "name": "Ram",
    "age": 23
}

# Adding multiple items
student.update({
    "GPA": 3.45,
    "course": "BCA"
})

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45, 'course': 'BCA'}

"""Explanation:
- update() receives another dictionary containing new key-value pairs.
- Python adds those pairs to the original dictionary.
- Both "GPA" and "course" are added."""

"""c. Adding Items Using update() with Keyword Arguments:

    You can also use keyword arguments inside update()."""

student = {
    "name": "Ram",
    "age": 23
}

student.update(GPA=3.45, course="BCA")

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45, 'course': 'BCA'}

"""Explanation:
- GPA=3.45 adds the GPA key and its value.
- course="BCA" adds the course key and its value.
- Python adds both items to the dictionary."""

"""d. Adding Items from a List of Tuples Using update():

    You can also add multiple items using a list of key-value tuples."""

student = {
    "name": "Ram",
    "age": 23
}

new_items = [
    ("GPA", 3.45),
    ("course", "BCA")
]

student.update(new_items)

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45, 'course': 'BCA'}

"""Explanation:
- Each tuple contains a key and its corresponding value.
- update() reads the tuples and adds their key-value pairs to the dictionary."""

"""e. Adding an Existing Key:

    What happens if you try to add a key that already exists?
    Python will update the existing value instead of creating a duplicate key."""

student = {
    "name": "Ram",
    "age": 23
}

student["age"] = 25

print(student)

## output:

{'name': 'Ram', 'age': 25}

"""Explanation:
- The "age" key already exists.
- Python replaces its old value 23 with 25.
- Dictionaries do not allow duplicate keys.
    
    The same thing happens with update():"""

student.update({"age": 26})

print(student)

## output:

{'name': 'Ram', 'age': 26}

"""Short note:

    Method	                            |   Purpose
    ===========================================================================================
    "student[""GPA""] = 3.45"	        |   Adds one item
    "student.update({""GPA"": 3.45})"	|   Adds one or multiple items
    student.update(GPA=3.45)	        |   Adds items using keyword arguments
    "student.update([(""GPA"", 3.45)])"	|   Adds items using a list of tuples

    Important: If a key already exists, Python updates its value rather than adding a duplicate."""


"""5.  Changing Dictionary Items:

    In Python, dictionaries are mutable, which means you can change their values after creating them.
    You can change an existing dictionary value using square brackets [] or the update() method.
    
    a. Changing a Value Using Square Brackets []:

    You can change an existing value by accessing its key and assigning a new value."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.20
}

# Changing the GPA
student["GPA"] = 3.75

print(student)

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.75}

"""Explanation:
- student["GPA"] accesses the existing GPA value.
- = 3.75 assigns a new value.
- The old value 3.20 is replaced with 3.75."""

"""b. Changing Multiple Values Using update():

    The update() method allows you to change multiple dictionary values at once."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.20,
    "course": "BCA"
}

# Changing multiple values
student.update({
    "age": 24,
    "GPA": 3.80,
    "course": "BIT"
})

print(student)

## output:

{'name': 'Ram', 'age': 24, 'GPA': 3.8, 'course': 'BIT'}

"""Explanation:
- update() checks the provided keys.
- If a key already exists, its value is replaced.
- Here, the age, GPA, and course values are updated."""

"""c. Changing Values Using Keyword Arguments:
    
    You can also use keyword arguments with update()."""

student = {
    "name": "Ram",
    "age": 23,
    "course": "BCA"
}

student.update(age=25, course="Computer Science")

print(student)

## output:

{'name': 'Ram', 'age': 25, 'course': 'Computer Science'}

"""Explanation:
- age=25 changes the existing age.
- course="Computer Science" changes the existing course.
- Both values are updated in the original dictionary."""

"""d. Changing Values Inside a Nested Dictionary:
    
    A nested dictionary is a dictionary stored inside another dictionary.
    You can change its values by accessing the outer key and then the inner key."""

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

# Changing the age of student1
students["student1"]["age"] = 24

print(students)

## output:

{'student1': {'name': 'Ram', 'age': 24}, 'student2': {'name': 'Sita', 'age': 22}}

"""Explanation:
- students["student1"] accesses the first student's dictionary.
- ["age"] accesses the age inside that dictionary.
- = 24 changes the age from 23 to 24."""

"""Difference Between Adding and Changing Dictionary Items:

    Adding	                        |   Changing
    ====================================================================
    Creates a new key-value pair.	|   Updates an existing key's value.
    The key does not already exist.	|   The key already exists.
    "student[""GPA""] = 3.5"	    |   "student[""GPA""] = 3.8
    
    Important note: Both operations use similar syntax. Python automatically determines
      whether to add a new key or update an existing one.
    """

"""6. Removing Dictionary Items:

    In Python, you can remove items from a dictionary using several methods and keywords.

    The main methods are:
    1. pop()
    2. popitem()
    3. clear()
    4. del"""

"""a. Removing an Item Using pop():

    The pop() method removes an item using its key and returns the value associated with that key.

    Syntax:
        dictionary.pop(key, default_value)
    """

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

# Removing the age item
removed_value = student.pop("age")

print("Removed value:", removed_value)
print("Updated dictionary:", student)

## output:

# Removed value: 23
# Updated dictionary: {'name': 'Ram', 'GPA': 3.45}

"""Explanation:
- pop("age") removes the "age" key-value pair.
- It returns the removed value, which is 23.
- We store that returned value in removed_value.
- The original dictionary is updated."""

"""Using a default value with pop():

    If the key does not exist, pop() raises a KeyError by default. 
    You can provide a default value to avoid this error."""

student = {
    "name": "Ram",
    "age": 23
}

result = student.pop("GPA", "Key not found")

print(result)
print(student)

## output:

# Key not found
# {'name': 'Ram', 'age': 23}

#   Here, "GPA" does not exist, so Python returns the default value instead of raising an error.

"""b. Removing the Last Inserted Item Using popitem():
    
    The popitem() method removes and returns the last inserted key-value pair."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

removed_item = student.popitem()

print("Removed item:", removed_item)
print("Updated dictionary:", student)

## output:

# Removed item: ('GPA', 3.45)
# Updated dictionary: {'name': 'Ram', 'age': 23}

"""Explanation:
- popitem() removes the last inserted item.
- It returns the removed key-value pair as a tuple.
- Here, ("GPA", 3.45) is returned and removed.

Important: If the dictionary is empty, popitem() raises a KeyError."""

"""c. Removing All Items Using clear():

    The clear() method removes all key-value pairs from a dictionary."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

student.clear()

print(student)

## output:

{}

"""Explanation:
- clear() removes every item.
- The dictionary still exists, but it becomes empty.
- Its data type remains dict."""

"""d. Removing an Item Using del:
    
    The del keyword removes a specific key-value pair using its key."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

del student["age"]

print(student)

## output:

{'name': 'Ram', 'GPA': 3.45}

"""Explanation:
- del student["age"] removes the "age" key and its value.
- The remaining items stay in the dictionary."""

"""Removing the Entire Dictionary:

    You can also use del to delete the dictionary variable completely."""

student = {
    "name": "Ram",
    "age": 23
}

del student

print(student)

## output:

#   NameError: name 'student' is not defined

"""Explanation:
- del student deletes the variable itself.
- The dictionary can no longer be accessed using student."""

"""Easy to remember:

    Method	                    |   Purpose
    =======================================================================================
    "pop(""age"")"	            |   Removes an item using its key and returns its value.
    popitem()	                |   Removes and returns the last inserted key-value pair.
    clear()	                    |   Removes all items but keeps the dictionary.
    "del dictionary[""age""]"	|   Deletes a specific key-value pair.
    del dictionary	            |   Deletes the dictionary variable.
    """

"""7. Checking if a Key Exists in a Dictionary:

    In Python, you can check whether a particular key exists in a dictionary using the in and not in operators.
    These operators return a Boolean value: True or False."""

"""a. Using the in Operator:

    The in operator checks whether a specified key exists in a dictionary."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

print("name" in student)
print("age" in student)
print("course" in student)

## output:

True
True
False

"""Explanation:
- "name" in student checks whether the "name" key exists. It returns True.
- "age" in student checks whether the "age" key exists. It returns True.
- "course" in student checks whether the "course" key exists. It returns False."""

"""b. Using the not in Operator:

    The not in operator checks whether a specified key does not exist in a dictionary."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

print("course" not in student)
print("name" not in student)

## output:

True
False

"""Explanation:
- "course" not in student returns True because the key does not exist.
- "name" not in student returns False because the key already exists."""

"""c. Checking Keys Using an if-else Statement:

    You can combine the in operator with conditional statements to perform different actions depending on 
    whether a key exists."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

if "GPA" in student:
    print("GPA is available.")
else:
    print("GPA is not available.")

## output:

# GPA is available.

"""Explanation:
- Python checks whether "GPA" exists in the dictionary.
- Since it exists, the condition becomes True.
- Therefore, Python executes the if block."""

"""d. Checking Whether a Value Exists:

    By default, the in operator checks dictionary keys, not values.
    To check whether a particular value exists, use the values() method."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

print("Ram" in student)
print("Ram" in student.values())

## output:

False
True

"""Explanation:
- "Ram" in student searches for "Ram" among the dictionary keys. It returns False.
- "Ram" in student.values() searches among the dictionary values. It returns True."""

"""Easy to remember:

    Operator	                    |   Purpose
    ========================================================================
    key in dictionary	            |   Checks whether a key exists.
    key not in dictionary	        |   Checks whether a key does not exist.
    value in dictionary.values()	|   Checks whether a value exists."""