    ## TUPLE EXERCISES  ##

# Part 1: Basic Tuple Practice
# 1. Create a tuple containing five fruits and print the first and last items.

# Creating a tuple of fruits
fruits = ("apple", "banana", "cherry", "mango", "melon")

# Displaying the first item
print(fruits[0])

# Displaying the last item using negative indexing
print(fruits[-1])

# output:
# apple
# melon

"""Explanation:
- fruits[0] accesses the first item because positive indexing starts from 0.
- fruits[-1] accesses the last item because negative indexing starts from the end of the tuple."""

# 2. Create a tuple of 8 numbers. Print the items at index 2, index 5, and the last index using negative indexing.

# Creating a tuple of numbers
numbers = (1, 2, 3, 4, 5, 6, 7, 8)

# Displaying the item at index 2
print(numbers[2])

# Displaying the item at index 5
print(numbers[5])

# Displaying the last item using negative indexing
print(numbers[-1])

# output:
# 3
# 6
# 8

"""Explanation:
Index	Item
numbers[2]	3
numbers[5]	6
numbers[-1]	8

Remember, numbers[-2] is the second-last item, numbers[-5] is the fifth-last item, and numbers[-8] is the first item."""

# 3. Create a tuple of 10 numbers. Use slicing to display the items from index 2 to index 7.

# Creating a tuple of numbers
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# Slicing from index 2 up to index 7
print(numbers[2:8])

# output:
# (3, 4, 5, 6, 7, 8)

"""Explanation:

In numbers[2:8]:
- 2 is the starting index and is included.
- 8 is the ending index and is excluded.
So Python returns items from index 2 through index 7."""


# 4. Create a tuple containing the numbers (10, 20, 30, 20, 40, 20, 50). Count how many times 20 appears.

# Creating a tuple of numbers
numbers = (10, 20, 30, 20, 40, 20, 50)

# Counting the occurrences of 20
print(numbers.count(20))

# output:
# 3

"""xplanation:

The count() method checks the tuple and returns how many times the specified item appears.
Here, 20 appears three times, so numbers.count(20) returns 3."""

# 5. Create a tuple of five names. Find the index of "Pema" using the index() method.

# Creating a tuple of names
names = ("Mark", "Pema", "Johnny", "Henry", "Ram")

# Finding the index of Pema
print(names.index("Pema"))

# output:
# 1

"""Explanation:

The index() method returns the index position of the first matching item.
"Pema" is the second item, but its index is 1 because indexing starts from 0."""

# Part 2: Tuple Operations

# 6. Create two tuples of numbers and join them using the + operator.

# Creating two tuples of numbers
number1 = (1, 2, 3, 4, 5)
number2 = (10, 20, 30)

# Combining both tuples into a new tuple
number = number1 + number2

# Displaying the combined tuple
print(number)

# output:
# (1, 2, 3, 4, 5, 10, 20, 30)

"""Explanation:

The + operator joins the items of number1 and number2 in order and creates a new tuple.
The original tuples remain unchanged."""

# 7. Create a tuple of three items and repeat it four times using the * operator.

# Creating a tuple of three numbers
number = (1, 2, 3)

# Repeating the tuple four times
result = number * 4

# Displaying the repeated tuple
print(result)

# output:
# (1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3)

"""Explanation:

The * operator repeats the entire tuple the specified number of times.
It does not multiply each individual item. For example, (1, 2, 3) * 4 repeats the sequence four times."""

# 8. Create a tuple of five numbers. Convert it into a list, change the second item, and convert it back into a tuple.

# Creating a tuple of numbers
number = (1, 2, 3, 4, 5)

# Converting the tuple into a list
number = list(number)

# Changing the second item
number[1] = 7

# Converting the list back into a tuple
number = tuple(number)

# Displaying the updated tuple
print(number)

# output:
# (1, 7, 3, 4, 5)

"""Tuples are immutable, so you cannot directly change their items.

You correctly used this process:
1. Convert the tuple into a list using list().
2. Change the second item using index 1.
3. Convert the list back into a tuple using tuple().
This is a common workaround when you need to modify a tuple."""

# 9. Create a tuple of six numbers. Remove the third item without modifying the original tuple.

# Creating a tuple of numbers
numbers = (1, 2, 3, 4, 5, 6)

# Creating a new tuple without the third item
result = numbers[:2] + numbers[3:]

# Displaying the new tuple
print(result)

# Displaying the original tuple
print(numbers)

# output:
# (1, 2, 4, 5, 6)
# (1, 2, 3, 4, 5, 6)

"""Explanation:

The third item is 3, and its index is 2.
- numbers[:2] gets the items before index 2: (1, 2)
- numbers[3:] gets the items after index 2: (4, 5, 6)
- + joins both parts into a new tuple.
The original tuple remains unchanged, which is exactly what the question asked."""

# 10. Create a tuple containing five numbers. Check whether 25 exists using the in operator. Also check whether 100 is absent using not in.

# 10. Check whether 25 exists and whether 100 is absent in a tuple.

# Creating a tuple of five numbers
numbers = (1, 2, 3, 4, 5)

# Checking whether 25 exists
print(25 in numbers)

# Checking whether 100 is absent
print(100 not in numbers)

# output:
# False
# True

"""Explanation:
- 25 in numbers returns False because 25 is not in the tuple.
- 100 not in numbers returns True because 100 is absent.
Both in and not in return Boolean values: True or False."""

        # Part 3: Unpacking and Nested Tuples

# 11. Create a tuple containing your name, age, and GPA. Unpack the tuple into three variables and print each variable.

# Creating a tuple of student information
student = ("Ram", 23, 3.45)

# Unpacking tuple items into variables
name, age, GPA = student

# Displaying each variable
print(name)
print(age)
print(GPA)

# output:
# Ram
# 23
# 3.45

"""Explanation:

name, age, GPA = student assigns each tuple item to a variable according to its position.
- "Ram" is assigned to name.
- 23 is assigned to age.
- 3.45 is assigned to GPA."""

# 12. Create a tuple of seven numbers. Use starred unpacking to store the first item in one variable, the last item in another variable, and
#  the remaining items in a list.

# Creating a tuple of seven numbers
numbers = (1, 2, 3, 4, 5, 6, 7)

# Unpacking the tuple
first, *rem, last = numbers

# Displaying the unpacked variables
print(first)
print(rem)
print(last)

# output:
# 1
# [2, 3, 4, 5, 6]
# 7

""" Explanation:
- first receives the first item.
- *rem collects the remaining middle items into a list.
- last receives the last item.
Remember that the starred variable collects items into a list, not a tuple."""

# 13. Create a nested tuple containing three students. Each inner tuple should contain a student's name and age.
#  Print the name of the second student.

# Creating a nested tuple
students = (
    ("Ram", 23),
    ("Sita", 25),
    ("Hari", 27)
)

# Accessing the second student's name
print(students[1][0])

# output:
# Sita

"""Explanation:

students[1] accesses the second inner tuple:

("Sita", 25)

Then [0] accesses the first item inside that tuple, which is "Sita"."""

# 14. Create a nested tuple containing three products. Each product should have a product name, price, and quantity. Use a loop to print each
#  product's information.

# Creating a nested tuple of products
products = (
    ("Laptop", 85000, 5),
    ("Mouse", 1200, 10),
    ("Keyboard", 2500, 7)
)

# Looping through each product and unpacking its information
for name, price, piece in products:
    print(name, price, piece)

# output:
# Laptop 85000 5
# Mouse 1200 10
# Keyboard 2500 7

"""Explanation:

Each inner tuple contains three items. During every loop iteration, Python unpacks those items into:
- name — product name
- price — product price
- piece — quantity
Your variable piece is perfectly valid. You could also call it quantity to make its meaning clearer."""

# 15. Create a tuple containing a string, integer, float, Boolean, and list. Print the data type of each item using a loop.

# Creating a tuple with different data types
info = ("ram", 21, 3.57, True, ["sita", 24])

# Looping through each item in the tuple
for item in info:
    print(type(item))

# output:
# <class 'str'>
# <class 'int'>
# <class 'float'>
# <class 'bool'>
# <class 'list'>

"""Explanation:

for item in info: takes one item from the tuple at a time.

type(item) checks the data type of the current item.

For example, "ram" is a string, 21 is an integer, and [ "sita", 24 ] is a list."""

    # Part 4: Logic and Functions

# 16. Create two tuples of numbers. Compare them using == and <. Print the results.

# Creating two tuples
number1 = (34, 56)
number2 = (57, 66)

# Comparing whether the tuples are equal
print(number1 == number2)

# Comparing whether number1 is smaller than number2
print(number1 < number2)

# output:
# False
# True

"""Explanation:
- number1 == number2 returns False because the tuples are different.
- number1 < number2 returns True because Python compares the first items: 34 < 57.
Python stops at the first pair of different items."""

# 17. Create a function that accepts a tuple of numbers and returns the sum of all numbers.

# Creating a tuple of numbers
numbers = (10, 20, 30, 40, 50)

# Defining a function to calculate the sum
def calculate_sum(numbers):
    total = 0

    for number in numbers:
        total += number

    return total

# Calling the function
result = calculate_sum(numbers)

# Displaying the result
print(result)

# output:
# 150

"""Explanation:
- def calculate_sum(numbers): defines a function named calculate_sum. It receives a tuple through the parameter numbers.
- total = 0 creates a variable to store the sum. We start from 0 because we haven't added anything yet.
- for number in numbers: loops through each number in the tuple.
- total += number adds the current number to total.
- return total sends the final sum back to the place where the function was called."""

# 18. Create a function that accepts a tuple of numbers and returns the smallest and largest numbers as a tuple.

# 18. Create a function that returns the smallest
# and largest numbers as a tuple.

# Creating a tuple of numbers
numbers = (45, 12, 89, 34, 67)

# Defining a function
def find_min_max(numbers):
    smallest = min(numbers)
    largest = max(numbers)

    return smallest, largest

# Calling the function
result = find_min_max(numbers)

# Displaying the result
print(result)

# output:
# (12, 89)

"""Explanation:
- min(numbers) finds the smallest value in the tuple.
- max(numbers) finds the largest value in the tuple.
- return smallest, largest returns both values together as a tuple."""

# 19. Create a function that accepts a tuple of student marks and returns the average mark.

# 19. Create a function that accepts a tuple of marks
# and returns the average mark.

# Creating a tuple of student marks
marks = (78, 85, 90, 88, 92)

# Defining a function to calculate the average
def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)

    return average

# Calling the function
result = calculate_average(marks)

# Displaying the average
print(result)

# output:
# 86.6

"""Explanation:
- sum(marks) adds all the marks in the tuple.
- len(marks) counts how many marks are in the tuple.
- total / len(marks) calculates the average.
- return average sends the calculated average back."""

    # Part 5: Real-World Interview Question

# Interview-style problem:
# Student Record Management
# You are given the following tuple containing student records:
# students = (    
# ("Mark", 78, 85, 90), 
# ("Pema", 88, 92, 79),  
# ("Tashi", 65, 70, 72),    
# ("Sonam", 95, 89, 94))

# Each inner tuple contains:
# - Student name
# - Marks in subject 1
# - Marks in subject 2
# - Marks in subject 3

# Student Record Management

# Creating a tuple of student records
students = (
    ("Lopsang", 78, 85, 90),
    ("Pema", 88, 92, 79),
    ("Tashi", 65, 70, 72),
    ("Sonam", 95, 89, 94)
)

# Displaying each student's information
for name, mark1, mark2, mark3 in students:
    total = mark1 + mark2 + mark3
    average = total / 3

    print("Name:", name)
    print("Marks:", mark1, mark2, mark3)
    print("Total:", total)
    print("Average:", average)
    print()

# Finding the highest and lowest scoring students
highest_student = students[0]
lowest_student = students[0]

for student in students:
    total = sum(student[1:])

    if total > sum(highest_student[1:]):
        highest_student = student

    if total < sum(lowest_student[1:]):
        lowest_student = student

# Displaying highest and lowest scoring students
print("Highest:", highest_student[0], sum(highest_student[1:]))
print("Lowest:", lowest_student[0], sum(lowest_student[1:]))

# Displaying students with average marks >= 80
for name, mark1, mark2, mark3 in students:
    average = (mark1 + mark2 + mark3) / 3

    if average >= 80:
        print(name, average)

# Function returning highest student's name and total
def highest_scoring_student(students):
    highest_student = students[0]

    for student in students:
        total = sum(student[1:])
        highest_total = sum(highest_student[1:])

        if total > highest_total:
            highest_student = student

    return highest_student[0], sum(highest_student[1:])

# Calling the function
result = highest_scoring_student(students)

print("Highest student record:", result)

# output:
# Name: Lopsang
# Marks: 78 85 90
# Total: 253
# Average: 84.33333333333333
#
# Name: Pema
# Marks: 88 92 79
# Total: 259
# Average: 86.33333333333333
#
# Name: Tashi
# Marks: 65 70 72
# Total: 207
# Average: 69.0
#
# Name: Sonam
# Marks: 95 89 94
# Total: 278
# Average: 92.66666666666667
#
# Highest: Sonam 278
# Lowest: Tashi 207
# Lopsang 84.33333333333333
# Pema 86.33333333333333
# Sonam 92.66666666666667
# Highest student record: ('Sonam', 278)

"""
Explanation:

   - Store student names and marks in nested tuples.
   - Use a for loop and unpacking to calculate each student's total and average.
   - Use sum(student[1:]) to calculate totals, then compare to find the highest and lowest.
   - Use if average >= 80 to find students with an average of 80 or above.
   - Create a function that loops through students, finds the highest total, and returns the student's name and total."""