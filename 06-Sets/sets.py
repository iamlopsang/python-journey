""" Python Chapter 06 — Sets

##  1. What is a Set?
    A set is a built-in Python data type used to store multiple items in a single variable.

    Sets have three main characteristics:
    - Unordered: Items do not have a fixed position or index.
    - Unchangeable elements: You cannot modify an existing element directly, but you can add or remove elements.
    - No duplicates: Sets automatically remove duplicate values. """

##  Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Displaying the set
print(fruits)

## output:

{'apple', 'banana', 'orange'}

"""The order of elements may vary because sets are unordered."""

"""a. Creating Sets Using Curly Brackets {}:

Sets are created by placing elements inside curly brackets {} separated by commas."""

# Creating a set of numbers
numbers = {10, 20, 30, 40, 50}

# Displaying the set
print(numbers)

## output:

{10, 20, 30, 40, 50}

"""b. Creating an Empty Set:

To create an empty set, use the set() constructor."""

# Creating an empty set
my_set = set()

# Displaying the set
print(my_set)

# Checking its data type
print(type(my_set))

## output:

# set()
# <class 'set'>

"""Note:
Using {} creates an empty dictionary, not an empty set.

##  Example:

my_set = {}

print(type(my_set))

## output:
<class 'dict'>
"""

"""c. Creating Sets with Different Data Types:

A set can contain different data types, such as strings, integers, floats, and Boolean values."""

##  Example:

# Creating a set with different data types
my_set = {"Lopsang", 23, 3.27, True}

# Displaying the set
print(my_set)

## output:

# The set contains all four values, but their display order may vary.

"""d. Creating Sets Using the set() Constructor:

The set() constructor converts an iterable, such as a list, tuple, or string, into a set."""

##  Example 1: Converting a List into a Set:-

# Creating a list
numbers = [10, 20, 20, 30, 40, 40]

# Converting the list into a set
my_set = set(numbers)

# Displaying the set
print(my_set)

## output:

{10, 20, 30, 40}

"""Note: Notice that duplicate values are automatically removed."""

##  Example 2: Converting a String into a Set

# Creating a string
name = "banana"

# Converting the string into a set
my_set = set(name)

# Displaying the set
print(my_set)

## output:

#   The set contains the unique characters b, a, and n (in no guaranteed order).

"""e. Understanding Duplicate Elements:

Sets do not allow duplicate values. If you provide the same value multiple times, Python keeps only one occurrence."""

##  Example:

# Creating a set with duplicate values
numbers = {10, 20, 20, 30, 30, 40, 40}

# Displaying the set
print(numbers)

## output:

{10, 20, 30, 40}

"""Even though we provided seven values, the set contains only four unique values."""


"""2. Accessing Set Items:

In Python, sets are unordered, meaning they do not have fixed positions or indexes. 
Therefore, you cannot access set elements using positive or negative indexing."""

"""a. Accessing Items Using Indexing:

Sets do not support indexing like lists and tuples."""

## Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Trying to access an item
print(fruits[0])

## output:

# TypeError: 'set' object is not subscriptable

"""Explanation:

- fruits[0] tries to access the first element.
- Sets do not support indexing.
- Therefore, Python raises a TypeError."""

"""b. Accessing Items Using a For Loop:

You can use a for loop to access and display individual elements of a set."""

##  Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Accessing items using a for loop
for fruit in fruits:
    print(fruit)

## output:

# apple
# banana
# orange

"""Explanation:
- The for loop visits each element in the set.
- The variable fruit stores one element at a time.
- print(fruit) displays the current element.
- Every element is visited once."""

"""c. Checking Set Items Using Membership Operators:

You can check whether an element exists in a set using in and not in."""

##  Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Checking whether an item exists
print("apple" in fruits)

# Checking whether an item does not exist
print("mango" not in fruits)

## output:

# True
# True

"""Explanation:
- "apple" in fruits checks whether apple exists.
- "mango" not in fruits checks whether mango is absent.
- Both conditions return Boolean values (True or False)."""

"""3. Checking Items in Sets:

Python provides membership operators to check whether an element exists in a set.

There are two membership operators:
1. in
2. not in"""

"""a. 1. in Operator:

The in operator checks whether an element exists in a set.

It returns:
- True if the element exists.
- False if the element does not exist."""

##  Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Checking whether an item exists
print("apple" in fruits)
print("mango" in fruits)

## output:

True
False

"""Explanation:
- "apple" in fruits returns True because apple exists.
- "mango" in fruits returns False because mango does not exist."""

"""b. not in Operator:

The not in operator checks whether an element does not exist in a set.

It returns:
- True if the element is absent.
- False if the element exists."""

##  Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Checking whether an item is absent
print("mango" not in fruits)
print("apple" not in fruits)

## output:

True
False

"""Explanation:
- "mango" not in fruits returns True because mango is absent.
- "apple" not in fruits returns False because apple exists."""

"""c. Using Membership Operators with If-Else:

You can use in and not in inside conditional statements to perform actions based on whether an item exists."""

##  Example:

# Creating a set
students = {"Ram", "Sita", "Hari"}

# Checking whether a student exists
if "Ram" in students:
    print("Student found")
else:
    print("Student not found")

##  output:

#   Student found

"""Explanation:
- Python checks whether "Ram" exists in students.
- Since it exists, the condition is True.
- Therefore, the if block executes."""

"""4. Adding Set Items:

    Python provides two main methods to add elements to an existing set:
    1. add()
    2. update()
    """

"""a. add() Method:

    The add() method adds one new element to a set.
    
        Syntax:
            set_name.add(element)"""

## Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Adding a new item
fruits.add("mango")

# Displaying the updated set
print(fruits)

## output:

{'apple', 'banana', 'orange', 'mango'}

"""Explanation:
- fruits.add("mango") adds mango to the set.
- The original set is modified.
- If the element already exists, Python does not add a duplicate.

Note: order can be vary.
"""

"""b. update() Method:

    The update() method adds multiple elements to a set from another iterable, such as a list, tuple, or another set.

    Syntax:
        set_name.update(iterable)"""

##  Example 1: Adding Items from a List:

# Creating a set
fruits = {"apple", "banana"}

# Creating a list
new_fruits = ["mango", "orange", "grapes"]

# Adding multiple items
fruits.update(new_fruits)

# Displaying the updated set
print(fruits)

## output:

{'apple', 'banana', 'mango', 'orange', 'grapes'}

"""Explanation:
- new_fruits is a list containing three elements.
- update() adds all elements from that list to fruits.
- Duplicate elements are automatically ignored."""


##  Example 2:Adding Items from Another Set

# Creating two sets
set1 = {10, 20, 30}
set2 = {30, 40, 50}

# Adding elements from set2 to set1
set1.update(set2)

# Displaying the updated set
print(set1)

## output:

{10, 20, 30, 40, 50}

"""Explanation:
- update() adds all elements from set2 into set1.
- The duplicate value 30 appears only once.
- set1 is modified, while set2 remains unchanged."""

"""5. Removing Set Items:

    Python provides different methods and keywords to remove elements from a set.

    The main ones are:
    1. remove()
    2. discard()
    3. pop()
    4. clear()
    5. del"""

"""a. remove() Method:

    The remove() method removes a specific element from a set.

    Syntax:
        set_name.remove(element)"""

## Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Removing an item
fruits.remove("banana")

# Displaying the updated set
print(fruits)

## output:

{'apple', 'orange'}

"""Explanation:
- remove("banana") removes banana from the set.
- The original set is modified.
- If the specified element does not exist, Python raises a KeyError."""

"""b. discard() Method:

    The discard() method also removes a specific element from a set.
    However, unlike remove(), it does not raise an error if the element does not exist.

    Syntax:
        set_name.discard(element)"""

## Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Removing an existing item
fruits.discard("banana")

# Removing a non-existing item
fruits.discard("mango")

# Displaying the updated set
print(fruits)

## output:

{'apple', 'orange'}

"""Explanation:
- discard("banana") removes banana.
- discard("mango") does nothing because mango does not exist.
- No error occurs."""

"""c. pop() Method:

    The pop() method removes and returns an arbitrary element from a set.
    Because sets are unordered, you cannot choose which element gets removed.

    Syntax:
        set_name.pop()"""

##  Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Removing an element
removed_item = fruits.pop()

# Displaying the removed item
print("Removed:", removed_item)

# Displaying the updated set
print("Remaining:", fruits)

## output:

# Removed: apple
# Remaining: {'banana', 'orange'}

"""Explanation:
- pop() removes an arbitrary element.
- The removed element is stored in removed_item.
- The remaining elements stay in the original set.
- Calling pop() on an empty set raises a KeyError."""

"""d. clear() Method:

    The clear() method removes all elements from a set.
    The set itself remains, but it becomes empty.

    Syntax:
        set_name.clear()"""

## Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Removing all elements
fruits.clear()

# Displaying the set
print(fruits)

## output:

set()

"""Explanation:
- clear() removes every element.
- The variable fruits still exists.
- An empty set is displayed as set()."""

"""e. del Keyword:

    The del keyword deletes the entire set variable.

    Syntax:
        del set_name"""

## Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Deleting the set
del fruits

# Trying to display the set
print(fruits)

## output:

# NameError: name 'fruits' is not defined

"""Explanation:
- del fruits deletes the variable fruits.
- The variable no longer exists.
- Trying to access it raises a NameError."""

"""Looping Through Sets:

    In Python, you can use loops to access and process each element in a set.
    Since sets are unordered, their elements do not have fixed positions. 
    A for loop is commonly used to iterate through them.

    a. Using a for Loop:
    A for loop visits each element in a set one at a time.

    Syntax:
        for variable in set_name:
            # Code to execute"""

##  Example:

# Creating a set
fruits = {"apple", "banana", "orange"}

# Looping through the set
for fruit in fruits:
    print(fruit)

## output:

# apple
# banana
# orange

"""Explanation:
- for fruit in fruits starts iterating through the set.
- fruit stores one element at a time.
- print(fruit) displays the current element.
- The loop continues until all elements have been visited."""

"""b. Using a for Loop with an if Statement:

    You can combine loops and conditional statements to check each element and perform a specific action."""

##  Example:

# Creating a set
numbers = {10, 15, 20, 25, 30}

# Checking even numbers
for num in numbers:
    if num % 2 == 0:
        print(num)

## output:

10
20
30

"""Explanation:
- The loop visits every number in the set.
- num % 2 == 0 checks whether the number is even.
- If the condition is True, Python prints that number.
- Odd numbers are skipped."""

"""c. Using a while Loop with Sets:

    A while loop can also process set elements, but because sets do not support indexing, you need another way to access them.
    One approach is to convert the set into a list first."""

##  Example:

# Creating a set
numbers = {10, 20, 30, 40}

# Converting the set into a list
number_list = list(numbers)

# Starting index
i = 0

# Looping through the list
while i < len(number_list):
    print(number_list[i])
    i += 1

## output:

10
20
30
40

"""Explanation:
- list(numbers) converts the set into a list.
- i = 0 starts the index at the first position.
- while i < len(number_list) continues while valid elements remain.
- number_list[i] accesses the current element.
- i += 1 moves to the next position."""

"""Note: Converting a set into a list does not guarantee a particular order."""

"""6. Joining Sets:

    In Python, you can join two or more sets to create a single set.
    Python provides three common ways to join sets:
    1. union() method
    2. update() method
    3. | operator"""

"""a. union() Method:

    The union() method combines elements from two or more sets and returns a new set containing all unique elements.

    Syntax:
        set1.union(set2)"""

##  Example1:

# Creating two sets
set1 = {"apple", "banana", "orange"}
set2 = {"mango", "banana", "grapes"}

# Joining two sets
result = set1.union(set2)

# Displaying the result
print(result)

## output:

{'apple', 'banana', 'orange', 'mango', 'grapes'}

"""Explanation:
- union() combines elements from both sets.
- The duplicate element "banana" appears only once.
- The result is stored in a new variable called result.
- The original sets remain unchanged."""

##  Example 2:

# Creating three sets
set1 = {10, 20, 30}
set2 = {30, 40, 50}
set3 = {50, 60, 70}

# Joining three sets
result = set1.union(set2, set3)

print(result)

## output:

{10, 20, 30, 40, 50, 60, 70}

"""b. update() Method:

    The update() method adds all unique elements from another set or iterable into the existing set.
    Unlike union(), it modifies the original set and does not return a new set.

    Syntax:
        set1.update(set2)"""

## Example:

# Creating two sets
set1 = {"apple", "banana"}
set2 = {"orange", "mango"}

# Updating set1 with set2
set1.update(set2)

# Displaying the updated set
print(set1)

## output:

{'apple', 'banana', 'orange', 'mango'}

"""Explanation:
- update() adds all elements from set2 into set1.
- The original set1 is modified.
- Duplicate elements are automatically ignored.
- set2 remains unchanged."""

"""c. 3. | Union Operator:

    Python also provides the | operator to join sets.
    It works like the union() method.

    Syntax:
        result = set1 | set2"""

## Example:

# Creating two sets
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# Joining sets using | operator
result = set1 | set2

print(result)

## output:

{1, 2, 3, 4, 5, 6}

"""Explanation:
- | combines elements from both sets.
- Duplicate elements are included only once.
- A new set is created.
- The original sets remain unchanged."""







