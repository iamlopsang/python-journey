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

"""c. Dictionary Comprehension with Strings:

    We can also use dictionary comprehension to create dictionaries from strings."""

## Example:

name = "Python"

letters = {index: letter for index, letter in enumerate(name)}

print(letters)

## output:

{0: 'P', 1: 'y', 2: 't', 3: 'h', 4: 'o', 5: 'n'}

"""Explanation:
- enumerate(name) provides both the index and character.
- index becomes the key.
- letter becomes the value."""

"""d. Dictionary Comprehension with if-else:

    We can use if-else to assign different values depending on a condition.
    
    Syntax:
        {key: value_if_true if condition else value_if_false for item in iterable}
    """

## Example:

numbers = [1, 2, 3, 4, 5, 6]

result = {
    num: "Even" if num % 2 == 0 else "Odd"
    for num in numbers
}

print(result)

## output:

{1: 'Odd', 2: 'Even', 3: 'Odd', 4: 'Even', 5: 'Odd', 6: 'Even'}

"""Explanation:
- Python checks whether each number is even.
- If true, it assigns "Even".
- Otherwise, it assigns "Odd".
- Every number becomes a dictionary key.

Important: Notice that the if-else expression comes before the for loop, unlike the filtering if condition we learned earlier."""

"""e. Dictionary Comprehension from Two Lists:

    We can use zip() to combine two lists and create a dictionary."""

## Example:

names = ["Ram", "Sita", "Hari"]
ages = [23, 22, 24]

students = {
    name: age
    for name, age in zip(names, ages)
}

print(students)

## output:

{'Ram': 23, 'Sita': 22, 'Hari': 24}

"""Explanation:
- zip(names, ages) combines corresponding elements.
- name receives an element from the names list.
- age receives the corresponding element from the ages list.
- Each name becomes a key, and each age becomes its value."""

"""f. Traditional Loop vs Dictionary Comprehension:

    Both approaches produce the same dictionary.

    Traditional for loop:"""

numbers = [1, 2, 3, 4, 5]

squares = {}

for num in numbers:
    squares[num] = num ** 2

print(squares)

"""Dictionary comprehension:"""

numbers = [1, 2, 3, 4, 5]

squares = {num: num ** 2 for num in numbers}

print(squares)

## output for both:

{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

"""The main difference is that dictionary comprehension lets us write the same logic in a shorter form."""

"""Quick revision:

    Concept	                |   Purpose
 ================================================================================ 
    Basic comprehension	    |   Creates a dictionary using a loop
    With if	                |   Includes items that satisfy a condition
    With strings	        |   Creates dictionaries from characters
    With if-else	        |   Assigns different values based on a condition
    With zip()	            |   Creates dictionaries from two lists

Remember: Dictionary comprehension is useful when you want to create a new dictionary from existing 
data using a loop or condition."""

"""16. Practical Applications of Dictionaries:

    This is the final topic of the Dictionaries chapter.
    In real-world Python programming, dictionaries are commonly used to store and manage structured information."""

"""a. Storing Student Information:

    A dictionary can store information about a student using key-value pairs."""

student = {
    "name": "Ram",
    "age": 23,
    "GPA": 3.45,
    "course": "BCA"
}

print("Name:", student["name"])
print("Age:", student["age"])
print("GPA:", student["GPA"])
print("Course:", student["course"])

## output:

# Name: Ram
# Age: 23
# GPA: 3.45
# Course: BCA

"""Explanation:

Each key represents a type of information, and its value stores the corresponding data."""

"""b. Storing Product Information:

    Dictionaries are useful for managing product details in shopping and inventory applications."""

product = {
    "product_id": 101,
    "name": "Laptop",
    "price": 85000,
    "quantity": 5
}

total_price = product["price"] * product["quantity"]

print("Product:", product["name"])
print("Total stock value:", total_price)

## output:

# Product: Laptop
# Total stock value: 425000

"""Explanation:
- product["price"] retrieves the product price.
- product["quantity"] retrieves the available quantity.
- Multiplying them calculates the total stock value."""

"""c. Counting Items Using Dictionaries:

    Dictionaries can count how many times each item appears in a list."""

fruits = ["apple", "banana", "apple", "orange", "banana", "apple"]

fruit_count = {}

for fruit in fruits:
    fruit_count[fruit] = fruit_count.get(fruit, 0) + 1

print(fruit_count)

## output:

{'apple': 3, 'banana': 2, 'orange': 1}

## Example:

fruit_count[fruit] = fruit_count.get(fruit, 0) + 1

"""
- fruit_count.get(fruit, 0) checks whether the fruit already exists.
- If it exists, Python gets its current count.
- If it doesn't exist, Python returns 0.
- + 1 increases the count.
- The updated count is stored in the dictionary."""

"""d. Managing Employee Records:

    Nested dictionaries can store information about multiple employees."""

employees = {
    "emp101": {
        "name": "Ram",
        "position": "Developer",
        "salary": 50000
    },
    "emp102": {
        "name": "Sita",
        "position": "Data Analyst",
        "salary": 45000
    }
}

for employee_id, details in employees.items():
    print("Employee ID:", employee_id)
    print("Name:", details["name"])
    print("Position:", details["position"])
    print("Salary:", details["salary"])
    print()

## output:

# Employee ID: emp101
# Name: Ram
# Position: Developer
# Salary: 50000

# Employee ID: emp102
# Name: Sita
# Position: Data Analyst
# Salary: 45000

"""Explanation:
- The outer dictionary stores employee IDs.
- Each employee ID contains another dictionary.
- The inner dictionaries store employee information.
- The loop retrieves each employee's information."""

"""e. Creating a Simple Login System:

    Dictionaries can store usernames and passwords in a basic practice application."""

users = {
    "ram123": "ram@123",
    "sita456": "sita@456"
}

username = input("Enter username: ")
password = input("Enter password: ")

if username in users and users[username] == password:
    print("Login successful!")
else:
    print("Invalid username or password.")

## output:

# Enter username: ram123
# Enter password: ram@123
# Login successful!

"""Explanation:
- username in users checks whether the username exists.
- users[username] == password checks whether the password matches.
- Both conditions must be true for successful login."""
