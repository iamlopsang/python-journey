"""15. Dictionary Comprehensions:

    Dictionary comprehension is a shorter way to create a dictionary using a single line of code.
    It allows us to create dictionaries using loops and conditions without writing a traditional for loop separately."""

"""a. Basic Dictionary Comprehension
    
    Syntax:
        {key: value for item in iterable}

    - key: The dictionary key.
    - value: The value assigned to that key.
    - item: Each item taken from the iterable.
    - iterable: A sequence such as a list, tuple, or range.
"""
## Example:

numbers = [1, 2, 3, 4, 5]

squares = {num: num ** 2 for num in numbers}

print(squares)

## output:

{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

"""Explanation:
1. numbers contains five numbers.
2. for num in numbers takes each number one by one.
3. num becomes the dictionary key.
4. num ** 2 calculates the square and becomes the value.
5. Python creates the dictionary automatically."""

"""b. Dictionary Comprehension with Conditions:

    We can use if to include only items that meet a particular condition.

    Syntax:
        {key: value for item in iterable if condition}"""

## Example:

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = {
    num: num ** 2
    for num in numbers
    if num % 2 == 0
}

print(even_numbers)

## output:

{2: 4, 4: 16, 6: 36, 8: 64}

"""Explanation:
- num % 2 == 0 checks whether the number is even.
- If the condition is True, Python includes that number in the dictionary.
- If the condition is False, Python skips it."""