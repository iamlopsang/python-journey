"""1. enumerate() — Loop with Index and Value:

The enumerate() function allows us to loop through a list while getting both the index and the value of each item."""

fruits = ["Apple", "Banana", "Orange"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

## output:

# 0 Apple
# 1 Banana
# 2 Orange

"""Explanation of enumerate:

    Think of a teacher calling attendance. Without roll numbers,
    she just says the names. With enumerate, she says each name with its roll number.

    You can do the same by hand with a counter:"""

## Traditional or lengthy code:

fruits = ["apple", "mango", "banana"]

i = 0
for fruit in fruits:
    print(i, fruit)
    i = i + 1

## enumerate version:

for i, fruit in enumerate(fruits):
    print(i, fruit)

## output of both code:

# 0 apple
# 1 mango
# 2 banana

"""How it works:

1. enumerate() gives two values for each item: the index and the value.
2. for i, fruit in ... unpacks each pair into two variables.
3. i stores the index, and fruit stores the actual item.
4. Round 1: i = 0 and fruit = "apple".
5. Round 2: i = 1 and fruit = "mango".
6. Round 3: i = 2 and fruit = "orange"."""

"""2. zip() — Combine Multiple Iterables:

    The zip() function combines corresponding items from two or more iterables."""

## Example:

names = ["Ram", "Sita", "Hari"]
ages = [23, 22, 24]

for name, age in zip(names, ages):
    print(name, age)

## output:

# Ram 23
# Sita 22
# Hari 24

"""Explanation of zip():

    zip just walks two lists side by side. You can do the same with a position number.
"""

## Example:

names = ["Asha", "Ram", "Sita"]
scores = [80, 90, 70]

for i in range(len(names)):
    print(names[i], scores[i])

## output:

# Asha 80
# Ram 90
# Sita 70

"""
Explanation:

1. names contains three students' names.
2. scores contains their corresponding scores.
3. len(names) returns 3 because the names list has three items.
4. range(3) generates the numbers 0, 1, 2.
5. The for loop uses these numbers as indexes.
6. names[i] accesses the name at the current index.
7. scores[i] accesses the score at the same index.
8. print() displays the name and its corresponding score."""