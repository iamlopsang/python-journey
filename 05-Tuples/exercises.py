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