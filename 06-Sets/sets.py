""" Python Chapter 06 — Sets

##  What is a Set?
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

"""1. Creating Sets Using Curly Brackets {}:

Sets are created by placing elements inside curly brackets {} separated by commas."""

# Creating a set of numbers
numbers = {10, 20, 30, 40, 50}

# Displaying the set
print(numbers)

## output:

{10, 20, 30, 40, 50}

"""2. Creating an Empty Set:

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

"""3. Creating Sets with Different Data Types:

A set can contain different data types, such as strings, integers, floats, and Boolean values."""

##  Example:

# Creating a set with different data types
my_set = {"Lopsang", 23, 3.27, True}

# Displaying the set
print(my_set)

## output:

# The set contains all four values, but their display order may vary.

"""4. Creating Sets Using the set() Constructor:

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

"""5. Understanding Duplicate Elements:

Sets do not allow duplicate values. If you provide the same value multiple times, Python keeps only one occurrence."""

##  Example:

# Creating a set with duplicate values
numbers = {10, 20, 20, 30, 30, 40, 40}

# Displaying the set
print(numbers)

## output:

{10, 20, 30, 40}

"""Even though we provided seven values, the set contains only four unique values."""




