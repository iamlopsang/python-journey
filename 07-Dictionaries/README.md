## Python Chapter 07 — Dictionaries

## About This Chapter:

This chapter covers Python dictionaries, one of the built-in data types used to store multiple items in key-value pairs. It explores dictionary creation, accessing and modifying items, removing elements, built-in dictionary methods, nested dictionaries, dictionary comprehensions, and different ways to work with dictionary data.

##  Topics Covered:

# 1.Introduction to Dictionaries:

> Understanding dictionaries and their characteristics,
> Understanding key-value pairs,
> Understanding ordered and mutable dictionaries,
> Understanding how dictionary keys must be unique,
> Understanding how duplicate keys are handled,
> Understanding how dictionaries store different data types.

# 2.Creating Dictionaries:

> Creating dictionaries using curly braces {},
> Creating empty dictionaries using {},
> Creating dictionaries using the dict() constructor,
> Creating dictionaries with different data types,
> Creating dictionaries using lists of tuples,
> Understanding dictionary keys and values.

# 3.Accessing Dictionary Items:

> Accessing dictionary values using keys,
> Using square brackets [] to access values,
> Understanding KeyError when accessing missing keys,
> Accessing values from dictionaries containing lists and tuples,
> Accessing nested dictionary elements.

# 4.Accessing Items Using get():

> Accessing dictionary values using get(),
> Understanding the difference between get() and square brackets [],
> Returning None when a key does not exist,
> Providing default values when accessing missing keys,
> Understanding how get() helps avoid KeyError.

# 5.Adding Dictionary Items:

> Adding new key-value pairs using square brackets [],
> Adding multiple items using update(),
> Adding items using the dict.update() method,
> Adding items using keyword arguments,
> Understanding how update() adds new items and updates existing ones.

# 6.Changing Dictionary Items:

> Modifying existing dictionary values using keys,
> Updating dictionary values using square brackets [],
> Changing multiple values using update(),
> Modifying values inside nested dictionaries,
> Understanding the difference between adding and changing dictionary items.

# 7.Removing Dictionary Items:

> Removing specific items using pop(),
> Removing the last inserted item using popitem(),
> Removing all dictionary items using clear(),
> Deleting specific keys using del,
> Deleting an entire dictionary using del,
> Understanding the differences between dictionary removal methods.

# 8.Checking if a Key Exists:

> Checking whether a key exists using the in operator,
> Checking whether a key does not exist using not in,
> Using membership operators in if statements,
> Checking whether a value exists using values(),
> Understanding Boolean results of membership checks.

# 9.Getting Dictionary Keys — keys():

> Accessing all dictionary keys using keys(),
> Understanding the dict_keys view object,
> Converting dictionary keys into a list,
> Looping through dictionary keys,
> Understanding how dictionary key views reflect changes.

# 10.Getting Dictionary Values — values():

> Accessing all dictionary values using values(),
> Understanding the dict_values view object,
> Converting dictionary values into a list,
> Looping through dictionary values,
> Understanding how dictionary value views reflect changes.

# 11.Getting Key-Value Pairs — items():

> Accessing key-value pairs using items(),
> Understanding the dict_items view object,
> Converting dictionary items into a list of tuples,
> Accessing keys and values together,
> Understanding how dictionary item views reflect changes.

# 12.Looping Through Dictionaries:

> Iterating through dictionary keys using for loops,
> Looping through dictionary values using values(),
> Looping through key-value pairs using items(),
> Unpacking dictionary key-value pairs inside loops,
> Using conditions to filter dictionary items,
> Looping through dictionary keys and accessing corresponding values,
> Working with nested loops in dictionaries.

# 13.Copying Dictionaries:

> Understanding dictionary assignment and references,
> Creating independent copies using copy(),
> Creating copies using the dict() constructor,
> Understanding the difference between assignment and copying,
> Understanding shallow copies and their limitations,
> Creating deep copies using copy.deepcopy(),
> Understanding how changes affect original and copied dictionaries.

# 14.Nested Dictionaries:

> Understanding nested dictionaries,
> Creating dictionaries inside dictionaries,
> Accessing items from nested dictionaries,
> Modifying values inside nested dictionaries,
> Adding new items to nested dictionaries,
> Removing items from nested dictionaries,
> Looping through nested dictionaries,
> Using nested loops to access keys and values,
> Working with multiple levels of nested dictionaries.

# 15.Dictionary Methods:

> Adding and updating items using update(),
> Removing items using pop(),
> Removing the last inserted item using popitem(),
> Removing all items using clear(),
> Accessing existing values using setdefault(),
> Adding missing keys with default values using setdefault(),
> Understanding the differences between dictionary methods.

# 16.Dictionary Comprehensions:

> Understanding dictionary comprehensions,
> Creating dictionaries using comprehension syntax,
> Performing operations on dictionary keys and values,
> Using conditions inside dictionary comprehensions,
> Using if-else expressions in dictionary comprehensions,
> Creating dictionaries from two lists using zip(),
> Understanding the difference between traditional for loops and dictionary comprehensions.

# 17.Practical Applications of Dictionaries:

> Storing and managing student information,
> Managing product information and inventory records,
> Counting items using dictionaries,
> Managing employee records using nested dictionaries,
> Creating basic login systems,
> Organizing structured information using key-value pairs,
> Applying dictionary methods to solve real-world problems.

## Exercises (exercises.py):

> Practising dictionary creation with different data types,
> Accessing dictionary values using keys and get(),
> Adding and modifying dictionary items,
> Removing dictionary items using built-in methods,
> Checking key and value membership,
> Accessing dictionary keys, values, and key-value pairs,
> Looping through dictionaries using for loops,
> Working with dictionary conditions and nested loops,
> Understanding dictionary assignment and independent copies,
> Creating and accessing nested dictionaries,
> Practising built-in dictionary methods,
> Creating dictionaries using dictionary comprehensions,
> Solving practical problems involving students, employees, products, and inventory records,
> Preparing for Python dictionary-related interview questions.

## What I Have Learned?

> Understanding dictionaries and their characteristics, including ordered, mutable, and unique keys.
> Creating dictionaries using curly braces, the dict() constructor, and different data types.
> Accessing, adding, modifying, and removing dictionary items using keys and built-in methods.
> Understanding the difference between square brackets [] and get().
> Checking dictionary keys and values using membership operators.
> Accessing dictionary keys, values, and key-value pairs using keys(), values(), and items().
> Looping through dictionaries and unpacking key-value pairs using for loops.
> Copying dictionaries and understanding assignment, shallow copies, and deep copies.
> Creating and working with nested dictionaries using multiple levels of key-value pairs.
> Using dictionary methods such as update(), pop(), popitem(), clear(), and setdefault().
> Creating dictionaries using comprehensions, expressions, and conditions.
> Applying dictionaries to solve practical problems involving student records, employee information, product    management, and item counting.

## Purpose:

To develop a strong foundation in Python dictionaries by understanding key-value pairs, practising dictionary operations and built-in methods, working with nested structures, and applying different techniques to store, manage, access, and organize structured data in real-world applications.

## Folder Structure:

07-dictionaries/
│
├── README.md
├── dict_basic.py
├── dict_comprehensions.py
├── dict_copying.py
├── dict_items_modify.py
├── dict_key_and_values.py
├── dict_methods.py
├── dict_nested_loop.py
└── exercises.py