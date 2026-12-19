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