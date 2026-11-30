"""16 Tuple Unpacking:

Tuple unpacking is assigning the items of a tuple to multiple variables in a single statement.
Each variable receives one item from the tuple according to its position.

     Syntax:

     variable1, variable2, variable3 = tuple_name
"""

## Example:Basic Tuple unpacking

# Creating a tuple
student = ("Leon", 22, 3.27)

# Unpacking tuple items
name, age, gpa = student

# Displaying the variables
print(name)
print(age)
print(gpa)

## output:

# Leon
# 22
# 3.27


"""Explanation:

The tuple contains three items:

Tuple item	Variable
"Lopsang"	->    name
22	        ->    age
3.27	    ->    gpa

Python assigns each item to the variable in the same position."""

##  Example 2: Unpacking a Tuple of Numbers

# Creating a tuple
numbers = (10, 20, 30)

# Unpacking
a, b, c = numbers

print(a)
print(b)
print(c)

## output:

10
20
30

"""Important: The number of variables must match
Normally, the number of variables must be equal to the number of tuple items."""

## Example:

numbers = (10, 20, 30)

a, b = numbers

## output:

# ValueError: too many values to unpack

"""There are three items but only two variables.

Similarly, if there are more variables than items, Python raises:"""

## ValueError: not enough values to unpack

"""17 : Asterisk * in Tuple Unpacking:

The asterisk * in tuple unpacking collects multiple remaining items into a list.
It is useful when you don't know how many items a tuple contains, or when you want to assign some items to separate variables and collect the rest together.
"""

##  Example 1: Collecting Remaining Items

# Creating a tuple
numbers = (10, 20, 30, 40, 50)

# Unpacking with asterisk
first, *rest = numbers

print(first)
print(rest)

## output:

10
[20, 30, 40, 50]

"""Explanation:

- first receives the first item, 10.
- *rest collects all remaining items into a list.
Notice that rest is a list, not a tuple."""

## Example 2:Collecting Items in the Middle

# Creating a tuple
numbers = (10, 20, 30, 40, 50)

# Unpacking
first, *middle, last = numbers

print(first)
print(middle)
print(last)

## output:

10
[20, 30, 40]
50

"""Explanation:

- first receives the first item.
- *middle collects all items between the first and last.
- last receives the last item.
"""

##  Example 3: Collecting Items at the Beginning

numbers = (10, 20, 30, 40, 50)

*beginning, last = numbers

print(beginning)
print(last)

## output:

[10, 20, 30, 40]
50

"""Note:

Important points
- Only one starred variable is allowed in a single unpacking assignment.
- The starred variable always collects the remaining items into a list.
- It can be placed at the beginning, middle, or end.
"""

"""18. Joining Tuples (+):

Joining tuples means combining two or more tuples into a new tuple using the + operator.
The original tuples remain unchanged because tuples are immutable.

     Syntax:
          new_tuple = tuple1 + tuple2
          """

## Example 1 :Joining Two Tuples:

# Creating two tuples
tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)

# Joining tuples
result = tuple1 + tuple2

print(result)

## output:

(10, 20, 30, 40, 50, 60)

"""Explanation:

The + operator places the items of tuple2 after the items of tuple1, creating a new tuple."""

## Example 2: Joining three tuples

# Creating three tuples
a = ("apple", "banana")
b = ("orange", "grape")
c = ("mango", "kiwi")

# Joining tuples
fruits = a + b + c

print(fruits)

## output:

('apple', 'banana', 'orange', 'grape', 'mango', 'kiwi')

"""Note: You can only use + to join compatible sequence types, such as tuple with tuple."""
# Example of it:

numbers = (10, 20, 30)

result = numbers + (40,)

print(result)

## output:

(10, 20, 30, 40)

# Remember: (40,) is a single-item tuple. (40) is just an integer inside parentheses.

"""19. Multiplying Tuples (*):

Multiplying a tuple means repeating the items of a tuple a specified number of times using the * operator.
It creates a new tuple without changing the original tuple.

     Syntax:
     new_tuple = tuple_name * number
"""

## Example 1: Repeating a Tuple

# Creating a tuple
numbers = (10, 20, 30)

# Repeating the tuple 3 times
result = numbers * 3

print(result)

## output

(10, 20, 30, 10, 20, 30, 10, 20, 30)

"""Explanation:

Python repeats the entire tuple three times in the same order.
"""

## Example 2: Multiplying a Tuple by 2

# Creating a tuple
fruits = ("apple", "banana")

# Repeating the tuple
result = fruits * 2

print(result)

## output:

('apple', 'banana', 'apple', 'banana')

## Example 3: Multiplying by 0

numbers = (10, 20, 30)

result = numbers * 0

print(result)

## output:

()

"""Explanation:

Multiplying a tuple by 0 creates an empty tuple.
"""

"""20. Tuple Methods (count() and index()):

Python tuples have two built-in methods:
- count() — counts how many times an item appears.
- index() — returns the index of the first occurrence of an item.

1. count() Method:

The count() method returns the number of times a specified item appears in a tuple.
     
     Syntax:
          tuple_name.count(item)
          """

##   Example:

# Creating a tuple
numbers = (10, 20, 10, 30, 10, 40)

# Counting how many times 10 appears
result = numbers.count(10)

print(result)

## output:

3

"""Explanation:

The number 10 appears three times in the tuple, so count(10) returns 3.
If the item does not exist, it returns 0.
"""

"""2. index() Method:

The index() method returns the index position of the first occurrence of a specified item in a tuple.
     
     Syntax:
          tuple_name.index(item)"""

## Example:

# Creating a tuple
fruits = ("apple", "banana", "mango", "banana")

# Finding the index of banana
result = fruits.index("banana")

print(result)

## output:

1

"""Explanation:

The item "banana" appears at index 1 and index 3.
The index() method returns only the first matching index, which is 1."""

##   Example: Finding an Item from a Specific Position

numbers = (10, 20, 30, 20, 40)

result = numbers.index(20, 2)

print(result)

##   output:

3

"""Explanation:

Here, index(20, 2) starts searching from index 2. It finds 20 at index 3."""

"""21. Converting Between Lists and Tuples:

     Python allows you to convert a list into a tuple and a tuple into a list using built-in functions.
     - list() converts an iterable into a list.
     - tuple() converts an iterable into a tuple.
     This is useful when you need to modify tuple items, because tuples are immutable but lists are mutable.
     
     1. Converting a Tuple into a List
          
          Syntax:
               list(tuple_name)"""

##  Example:

# Creating a tuple
fruits = ("apple", "banana", "mango")

# Converting tuple into a list
fruit_list = list(fruits)

print(fruit_list)

## output:

# ['apple', 'banana', 'mango']

"""Explanation:

     The list() function takes the items from the tuple and creates a new list containing those items.
          you can modify the list:"""

fruits = ("apple", "banana", "mango")

fruit_list = list(fruits)

# Changing an item
fruit_list[0] = "orange"

print(fruit_list)

## output:

#    ['orange', 'banana', 'mango']

#    The original tuple remains unchanged.

"""2. Converting a List into a Tuple
     
     Syntax:
          tuple(list_name)"""

##   Example:

# Creating a list
numbers = [10, 20, 30, 40]

# Converting list into a tuple
number_tuple = tuple(numbers)

print(number_tuple)

## output:

(10, 20, 30, 40)

"""Explanation:

The tuple() function takes the items from the list and creates a new tuple containing those items.
The new tuple is immutable."""

"""22. Nested Tuples:

A nested tuple is a tuple that contains one or more tuples as its items.
In simple words, a tuple inside another tuple is called a nested tuple."""

##   Example 1: Creating a Nested Tuple

# Creating a nested tuple
students = (
    ("Mark", 22),
    ("Lee", 21),
    ("Tashi", 23)
)

print(students)

## output:

(('Mark', 22), ('Lee', 21), ('Tashi', 23))

"""Explanation:

Here, students is the main tuple, and each student's information is stored in a separate inner tuple.
"""

##   Example 2: Accessing Items in a Nested Tuple

students = (
    ("Mark", 22),
    ("Lee", 21),
    ("Tashi", 23)
)

# Accessing the first inner tuple
print(students[0])

# Accessing the name of the first student
print(students[0][0])

# Accessing the age of the first student
print(students[0][1])

## output:

# ('Mark', 22)
# Mark
# 22

"""Explanation:

- students[0] accesses the first inner tuple.
- students[0][0] accesses the first item of that inner tuple.
- students[0][1] accesses the second item of that inner tuple.
You can think of it as accessing the outer tuple first, then the inner tuple."""

##   Example 3: Looping Through a Nested Tuple

students = (
    ("Mark", 22),
    ("Lee", 21),
    ("Tashi", 23)
)

for student in students:
    print(student)

## output:

('Mark', 22)
('Lee', 21)
('Tashi', 23)

## You can also unpack each inner tuple while looping:

for name, age in students:
    print(name, age)

## output:

# Mark 22
# Lee 21
# Tashi 23

"""23. Tuples with Different Data Types:

     A tuple can contain items of different data types in the same collection, such as strings, integers, floats,
     Booleans, and even other collections.
     Python tuples do not require all items to have the same data type."""

## Example 1: Creating a Tuple with Different Data Types

# Creating a tuple with different data types
student = ("Lin", 22, 3.27, True)

print(student)

## output:

('Lin', 22, 3.27, True)

##   Example 2: Checking the Data Type of Each Item

student = ("Lopsang", 22, 3.27, True)

for item in student:
    print(type(item))

## output:

# <class 'str'>
# <class 'int'>
# <class 'float'>
# <class 'bool'>

## Example 3: A Tuple Containing a List

# Creating a tuple containing a list
data = ("Python", 3, [10, 20, 30])

print(data)

## output:

('Python', 3, [10, 20, 30])

"""A tuple can contain a list, dictionary, or another tuple.

Remember: the tuple itself is immutable, but if it contains a mutable object 
like a list, the list's contents can still be changed."""

"""24. Tuple Comparison:

     Tuple comparison means comparing two tuples using comparison operators such as ==, !=, <, >, <=, and >=.
     Python compares tuples item by item, from left to right.
     It stops at the first pair of items that are different."""

##   Example 1: Comparing Two Tuples with ==

# Creating two tuples
tuple1 = (10, 20, 30)
tuple2 = (10, 20, 30)

# Comparing tuples
print(tuple1 == tuple2)

## output

True

"""Explanation:
     Both tuples contain the same items in the same order, so the result is True."""

##   Example 2: Comparing Tuples with <

tuple1 = (10, 20, 30)
tuple2 = (10, 25, 30)

print(tuple1 < tuple2)

##   output:

True

"""Explanation:

     Python compares the items:
     - 10 and 10 are equal, so it moves to the next pair.
     - 20 and 25 are different.
     - Since 20 < 25, the first tuple is considered smaller.
     Python does not need to compare 30.
"""

##   Example 3: Comparing Tuples with Different Lengths

tuple1 = (10, 20)
tuple2 = (10, 20, 30)

print(tuple1 < tuple2)

## output:

True

"""Explanation:

When all items in the shorter tuple match the beginning of the longer tuple, the shorter tuple is considered smaller."""

##   Example 4: Comparing Tuples with !=

tuple1 = ("apple", "banana")
tuple2 = ("apple", "mango")

print(tuple1 != tuple2)

## output:

True

"""Explanation:

     The tuples are different because their second items are not the same.
"""

"""25. Using Tuples in Functions (Basic):

     A tuple can be passed to a function as an argument or returned from a function.
     This is useful when you want a function to work with multiple values or return multiple results together.

     25.1 Passing a Tuple to a Function:

     You can pass a tuple to a function just like any other variable."""

##   Example:

# Creating a tuple
numbers = (10, 20, 30)

# Defining a function
def display_numbers(values):
    print(values)

# Calling the function
display_numbers(numbers)

##   output:

(10, 20, 30)

"""Explanation:

     -numbers contains a tuple.
     -The tuple is passed to the function as values.
     -The function prints the tuple."""

"""25.2 Returning a Tuple from a Function:

A function can return multiple values separated by commas. Python automatically packs those values into a tuple."""

##   Example:

# Defining a function
def get_student():
    name = "John"
    age = 22
    gpa = 3.27

    return name, age, gpa

# Calling the function
student = get_student()

print(student)

## output:

('John', 22, 3.27)

"""Explanation:

The statement:

     return name, age, gpa
     
     => returns the three values as a tuple."""

"""25.3 Unpacking a Tuple Returned by a Function:

You can directly unpack the returned tuple into multiple variables."""

def get_student():
    return "Jack", 22, 3.27

# Unpacking returned values
name, age, gpa = get_student()

print(name)
print(age)
print(gpa)

## output:

# Jack
# 22
# 3.27

"""Explanation:

Python returns a tuple, and tuple unpacking assigns each item to its corresponding variable.
"""