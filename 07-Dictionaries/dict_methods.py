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

"""b. pop():

    The pop() method removes an item using its key and returns the removed value."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

# Removing the age item
removed_value = student.pop("age")

print("Removed:", removed_value)
print(student)

## output:

# Removed: 23
# {'name': 'Ram', 'GPA': 3.45}

"""Explanation: 

    pop("age") removes the key "age" and its value 23. It also returns the removed value, which is stored in removed_value.

    You can also provide a default value to avoid an error if the key doesn't exist:"""

student.pop("address", "Key not found")

"""c. popitem():

    The popitem() method removes and returns the last inserted key-value pair."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45
}

removed_item = student.popitem()

print("Removed:", removed_item)
print(student)

## output:

# Removed: ('GPA', 3.45)
# {'name': 'Ram', 'age': 23}

"""Explanation: 
Since "GPA": 3.45 was the last inserted item, popitem() removes it and returns it as a tuple."""

"""d. clear():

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
The dictionary still exists, but all its items have been removed."""

"""e. setdefault():

The setdefault() method returns the value of a key if it exists. If the key does not exist,
it adds the key with a default value and returns that value."""

student = {
    "name": "Ram",
    "age": 23
}

result = student.setdefault("name", "Sita")

print(result)
print(student)

## output:

# Ram
# {'name': 'Ram', 'age': 23}

"""Explanation:
The key "name" already exists, so Python returns its existing value "Ram". It does not replace it with "Sita"."""

## Example 2: Key does not exist:

student = {
    "name": "Ram",
    "age": 23
}

result = student.setdefault("GPA", 3.45)

print(result)
print(student)

## output:

3.45
{'name': 'Ram', 'age': 23, 'GPA': 3.45}

"""Explanation:
The key "GPA" does not exist, so Python adds it with the default value 3.45 and returns that value."""

"""Quick Revision of topic:

    Method	        |   Purpose
    =======================================================================================
    update()	    |   Adds or updates items
    pop()	        |   Removes an item using its key
    popitem()	    |   Removes the last inserted item
    clear()	        |   Removes all items
    setdefault()	|   Returns an existing value or adds a missing key with a default value"""
