"""     Section 1: Basic Set Operations
        Beginner
"""
""" 1. Create a set containing five different programming languages and print it."""

# Creating a set of five programming languages
languages = {"Python", "Java", "C++", "JavaScript", "C#"}

# Printing the set
print(languages)

# Possible output:
# {'Python', 'Java', 'C++', 'JavaScript', 'C#'}

"""Explanation:
- Curly braces {} are used to create a set containing items.
- A set stores unique values, so duplicate items are automatically removed.
- Sets are unordered, so the output order may be different each time."""

""" 2. Create an empty set and add three numbers to it."""

# Creating an empty set
numbers = set()

# Adding three numbers to the set
numbers.add(1)
numbers.add(2)
numbers.add(3)

# Printing the set
print(numbers)

# Possible output:
# {1, 2, 3}

"""Explanation:
- set() creates an empty set.
- {} creates an empty dictionary, not an empty set.
- add() inserts one item into an existing set.
- add() modifies the original set and returns None. That is why assigning its result to num1 makes num1 become None.
- You can also add all three numbers using update({1, 2, 3})."""

"""3. Create a set containing duplicate numbers. Print the set and observe what happens to duplicate values."""

# Creating a set with duplicate numbers
num = {10, 20, 3, 3, 45, 6, 6, 8}

# Printing the set
print(num)

# Possible output:
# {3, 6, 8, 10, 45, 20}

"""Explanation:
- Sets automatically remove duplicate values.
- Although 3 and 6 appear twice when creating the set, each is stored only once.
- Sets do not guarantee a particular display order."""

""" 4. Create a set containing different data types: string, integer, float, and Boolean."""

# Creating a set with different data types
info = {"John", 23, 23.490, True}

# Printing the set
print(info)

# Possible output:
# {'John', 23, 23.49, True}

"""Explanation:
- A set can contain different data types.
- "John" is a string.
- 23 is an integer.
- 23.490 is a float.
- True is a Boolean value.
- Python treats 23.490 as 23.49 because trailing zeros after the decimal point do not change the value."""

""" 5. Convert the following list into a set and print the result:
    numbers = [10, 20, 30, 10, 40, 20, 50]"""

# Creating a list containing duplicate numbers
numbers = [10, 20, 30, 10, 40, 20, 50]

# Converting the list into a set
number = set(numbers)

# Printing the set
print(number)

# Possible output:
# {40, 10, 50, 20, 30}

"""Explanation:
- set() converts an iterable, such as a list, into a set.
- Duplicate values are automatically removed.
- The original list remains unchanged.
- The order of elements is not guaranteed."""

""" 6. Create a set of five fruits. Check whether "apple" exists using in and whether "mango" is absent using not in."""

# Creating a set of five fruits
fruits = {"Apple", "Banana", "Mango", "Orange", "Grapes"}

# Checking whether Apple exists
print("Apple" in fruits)

# Checking whether Mango is absent
print("Mango" not in fruits)

# Output:
# True
# False

"""Explanation:
- in checks whether an item exists in a set.
- not in checks whether an item does not exist in a set.
- Both operators return Boolean values (True or False).
- Python is case-sensitive, so "Apple" and "apple" are different strings."""

""" 7. Explain why the following code produces an error:
   fruits = {"apple", "banana", "orange"}print(fruits[0])"""

fruits = {"apple", "banana", "orange"}
print(fruits[0])

## output:

#   TypeError: 'set' object is not subscriptable

"""Explanation:
- Sets are unordered collections, meaning they do not maintain a fixed positional order.
- Sets do not support indexing or slicing.
- fruits[0] produces a TypeError because sets cannot be accessed using an index.
- Sets are mutable, meaning we can add or remove elements after creating them. However, their elements must be hashable."""

""" Section 2: Adding, Removing and Looping
         Beginner
"""
""" 8. Create a set of five numbers. Add one new number using add()."""

# Creating a set of five numbers
num = {1, 2, 3, 4, 5}

# Adding a new number
num.add(6)

# Printing the updated set
print(num)

# Possible output:
# {1, 2, 3, 4, 5, 6}

"""Explanation:
- add() inserts one new element into a set.
- It modifies the original set.
- If the element already exists, it will not be added again."""

""" 9. Create a set of programming languages and add multiple languages from a list using update()."""

# Creating a set of programming languages
languages = {"Python", "Java", "C++", "JavaScript", "C#"}

# Creating a list of additional languages
new_languages = ["C", "Go"]

# Adding multiple languages using update()
languages.update(new_languages)

# Printing the updated set
print(languages)

# Possible output:
# {'Python', 'Java', 'C++', 'JavaScript', 'C#', 'C', 'Go'}

"""Explanation:
- update() adds multiple elements from an iterable to a set.
- Here, new_languages is a list containing two languages.
- Both "C" and "Go" are added to the original set.
- Unlike add(), update() can accept multiple elements through an iterable."""

"""Note: 
    - add() → Adds one element.
    - update() → Adds multiple elements from an iterable."""

"""10. Create a set of five animals. Remove "lion" using remove() and display the updated set."""

# Creating a set of five animals
animals = {"Lion", "Tiger", "Elephant", "Giraffe", "Zebra"}

# Removing Lion from the set
animals.remove("Lion")

# Printing the updated set
print(animals)

# Possible output:
# {'Tiger', 'Elephant', 'Giraffe', 'Zebra'}

"""Explanation:
- remove("Lion") removes the specified element from the set.
- The original set is modified.
- If "Lion" does not exist, Python raises a KeyError."""

"""11. Create a set of numbers. Try removing an element that does not exist using both remove() and discard(). Observe the difference."""

# Creating a set of numbers
num = {1, 2, 3, 4, 5}

# Removing a non-existing element using discard()
num.discard(6)

# Printing the set
print(num)

# Output:
# {1, 2, 3, 4, 5}

"""Explanation:
    Method	    |   If element exists	|   If element does not exist
    ----------------------------------------------------------------
    remove()	|   Removes it	        |   Raises KeyError
    discard()	|   Removes it	        |   Does nothing                """

""" 12. Create a set of ten numbers and use a for loop to display only numbers greater than 5."""

# Creating a set of ten numbers
num = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

# Looping through the set
for nums in num:

    # Checking whether the number is greater than 5
    if nums > 5:
        print(nums)

# Possible output:
# 6
# 7
# 8
# 9
# 10

"""Explanation:
- for nums in num takes each element from the set one by one.
- if nums > 5 checks whether the current number is greater than 5.
- print(nums) displays only the numbers that satisfy the condition.
- The output order is not guaranteed because sets are unordered."""

""" 13. Create a set of numbers, convert it into a list, and use a while loop to display every element."""

# Creating a set of numbers
num = {1, 2, 3, 4, 5}

# Converting the set into a list
nums = list(num)

# Creating an index variable
i = 0

# Looping through the list
while i < len(nums):

    # Printing each element
    print(nums[i])

    # Increasing the index
    i += 1

# Possible output:
# 1
# 2
# 3
# 4
# 5

"""Explanation:
- list(num) converts the set into a list.
- i = 0 starts the index from the first position.
- while i < len(nums) continues the loop while the index is smaller than the list length.
- nums[i] accesses the element at the current index.
- i += 1 increases the index by one so the loop moves to the next element.
- The list order comes from the set's iteration order, which is not guaranteed."""

""" Section 3: Set Operations and Relationships
         Intermediate       """

""" 14. Create two sets of numbers and combine them using union()."""

# Creating two sets of numbers
num1 = {1, 2, 3}
num2 = {2, 3, 4}

# Combining both sets using union()
num = num1.union(num2)

# Printing the combined set
print(num)

# Possible output:
# {1, 2, 3, 4}

"""Explanation:
- union() combines elements from two or more sets.
- Duplicate elements are automatically removed.
- It returns a new set without modifying the original sets.
- Here, 2 and 3 appear in both sets, so they are included only once."""

"""15. Create two sets of fruits and find their common elements using intersection()."""

# Creating two sets of fruits
fruits1 = {"Apple", "Banana"}
fruits2 = {"Mango", "Orange", "Banana"}

# Finding common fruits using intersection()
fruit = fruits1.intersection(fruits2)

# Printing the common fruits
print(fruit)

# Output:
# {'Banana'}

"""Explanation:
- intersection() finds elements that exist in both sets.
- "Banana" is present in both sets.
- "Apple", "Mango", and "Orange" are not common to both sets.
- It returns a new set without modifying the original sets."""

"""16. Given the following sets, find the elements that exist only in Set A.
A = {10, 20, 30, 40, 50}  B = {30, 40, 60, 70}
"""

# Creating two sets
A = {10, 20, 30, 40, 50}
B = {30, 40, 60, 70}

# Finding elements that exist only in Set A
result = A.difference(B)

# Printing the result
print(result)

# Output:
# {10, 20, 50}

"""Explanation:
- difference() finds elements that exist in the first set but not in the second set.
- Here, 10, 20, and 50 exist only in Set A.
- 30 and 40 are excluded because they exist in both sets.
- A.difference(B) is different from B.difference(A) because the operation is directional."""

""" 17. Using the same sets, find the symmetric difference."""

# Finding elements that exist in either set but not both
result = A.symmetric_difference(B)

# Printing the result
print(result)

# Output:
# {10, 20, 50, 60, 70}

"""Explanation:
- symmetric_difference() returns elements that exist in either set but not in both.
- It excludes common elements.
- Here, 30 and 40 are excluded because they exist in both sets."""

"""18. Create three sets and find the elements common to all three sets."""

# Creating three sets
set1 = {10, 20, 30, 40, 50}
set2 = {20, 30, 50, 60, 70}
set3 = {10, 20, 30, 80, 90}

# Finding common elements in all three sets
result = set1.intersection(set2, set3)

# Printing the result
print(result)

# Output:
# {20, 30}

"""Explanation:
- intersection() finds common elements between sets.
- You can provide multiple sets as arguments.
- 20 and 30 are the only elements present in all three sets."""

""" 19. Create two sets and check whether the first set is a subset of the second set."""

# Creating two sets
set1 = {10, 20, 30, 40, 50}
set2 = {20, 30, 50, 60, 70}

# Checking whether set1 is a subset of set2
result = set1.issubset(set2)

# Printing the result
print(result)

# Output:
# False

"""Explanation:
- issubset() checks whether every element of the first set exists in the second set.
- Here, 10 and 40 are missing from set2.
- Therefore, the result is False.

Note: A set is a subset only when all its elements exist in the other set."""

""" 20. Create two sets and check whether they are disjoint."""

# Creating two sets
set1 = {10, 20, 30, 40, 50}
set2 = {60, 70, 80, 90, 100}

# Checking whether the sets are disjoint
result = set1.isdisjoint(set2)

# Printing the result
print(result)

# Output:
# True

"""Explanation:
- isdisjoint() checks whether two sets have no common elements.
- Here, both sets contain completely different numbers.
- Therefore, the result is True."""

""" 21. Explain the difference between the following operations using examples:
 - union()
 - intersection()
 - difference()
 - symmetric_difference()"""

# Creating two sets
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 60, 70, 80}

# Combining both sets
res1 = set1.union(set2)

# Finding common elements
res2 = set1.intersection(set2)

# Finding elements only in set1
res3 = set1.difference(set2)

# Finding elements that exist in either set but not both
res4 = set1.symmetric_difference(set2)

# Printing the results
print("Union:", res1)
print("Intersection:", res2)
print("Difference:", res3)
print("Symmetric Difference:", res4)

# Possible output:
# Union: {10, 20, 30, 40, 50, 60, 70, 80}
# Intersection: {30, 40}
# Difference: {10, 20, 50}
# Symmetric Difference: {10, 20, 50, 60, 70, 80}

"""Explanation:

    Method	                |   Meaning
    -----------------------------------------------------------------------------------------
    union()	                |   Combines all unique elements from both sets.
    intersection()	        |   Finds elements common to both sets.
    difference()	        |   Finds elements that exist in the first set but not the second.
    symmetric_difference()	|   Finds elements that exist in either set but not both.

Points to note:
 Symmetric difference does not mean the intersection of both sets. It means the opposite: it excludes the common elements."""

""" Section 4: Output-Based Questions
    # Intermediate
    # Predict the output before running each code."""

""" 22.
 numbers = {10, 20, 30, 20, 40, 10}
 print(len(numbers))
 print(20 in numbers)
 print(50 not in numbers)"""

numbers = {10, 20, 30, 20, 40, 10}

print(len(numbers))
print(20 in numbers)
print(50 not in numbers)

# Output:
# 4
# True
# True

"""Explanation:
- len(numbers) returns 4 because duplicate values are removed. The unique elements are 10, 20, 30, and 40.
- 20 in numbers returns True because 20 exists.
- 50 not in numbers returns True because 50 does not exist."""

""" 23.
 A = {1, 2, 3, 4}
 B = {3, 4, 5, 6}
 print(A - B)
 print(B - A)
 print(A & B)"""

# Creating two sets
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Finding elements only in A
print(A - B)

# Finding elements only in B
print(B - A)

# Finding common elements
print(A & B)

# Output:
# {1, 2}
# {5, 6}
# {3, 4}

"""Explanation:
- A - B finds elements only in A.
- B - A finds elements only in B.
- A & B finds common elements between both sets."""

""" 24.
 fruits = {"apple", "banana", "orange"}
 new_fruits = fruitsnew_fruits.add("mango")
 print(fruits)
 print(new_fruits)"""

# Creating a set of fruits
fruits = {"apple", "banana", "orange"}

# Assigning the same set to another variable
new_fruits = fruits

# Adding a new fruit
new_fruits.add("mango")

# Printing both sets
print(fruits)
print(new_fruits)

# ouput:

{'apple', 'banana', 'orange', 'mango'}
{'apple', 'banana', 'orange', 'mango'}

"""Explanation:
- new_fruits = fruits does not create a new set.
- Both variables refer to the same set in memory.
- When you add "mango" using new_fruits, the original fruits set also changes.
- Therefore, both print statements display the same elements."""

""" 25.
 numbers = {10, 20, 30}
 new_numbers = numbers.copy()
 new_numbers.add(40)
 print(numbers)
 print(new_numbers)"""

# Creating a set of numbers
numbers = {10, 20, 30}

# Creating an independent copy
new_numbers = numbers.copy()

# Adding a number to the copied set
new_numbers.add(40)

# Printing both sets
print(numbers)
print(new_numbers)

# Possible output:
# {10, 20, 30}
# {10, 20, 30, 40}

"""Explanation:
- copy() creates an independent copy of the original set.
- Adding 40 to new_numbers does not affect numbers.
- Therefore, the original set remains unchanged."""

"""26.
 numbers = [1, 2, 2, 3, 3, 4, 5, 5]
 unique_numbers = {num ** 2 for num in numbers}
 print(unique_numbers)"""

# Creating a list containing duplicate numbers
numbers = [1, 2, 2, 3, 3, 4, 5, 5]

# Squaring each number using set comprehension
unique_numbers = {num ** 2 for num in numbers}

# Printing the set
print(unique_numbers)

# Possible output:
# {1, 4, 9, 16, 25}

"""Explanation:
- num ** 2 squares each number.
- For example, 2 ** 2 = 4 and 3 ** 2 = 9.
- Set comprehension automatically removes duplicate results.
- The final set contains five unique squared values."""


""" Section 5: Real-World Coding Problems
 Practical
 These problems are closer to the type of tasks you may encounter in internships and entry-level Python developer interviews."""

""" 27. Remove Duplicate Student Names

 Given the following list, remove duplicate names and display only unique names.
 students = ["Ram", "Sita", "Hari", "Ram", "Gita", "Sita"] """

# Creating a list of student names
students = ["Ram", "Sita", "Hari", "Ram", "Gita", "Sita"]

# Converting the list into a set to remove duplicates
unique_students = set(students)

# Printing unique student names
print(unique_students)

# Possible output:
# {'Ram', 'Sita', 'Hari', 'Gita'}

"""Explanation:
- set(students) converts the list into a set.
- Sets automatically remove duplicate values.
- Each student name appears only once.
- The order of names is not guaranteed because sets are unordered."""

""" 28. Find Common Courses

 Two students are enrolled in different courses.
 student1 = {"Python", "SQL", "Excel", "Django"}
 student2 = {"Python", "JavaScript", "SQL", "HTML"}

  Find the courses both students are learning.
"""
# Creating sets of courses for two students
student1 = {"Python", "SQL", "Excel", "Django"}
student2 = {"Python", "JavaScript", "SQL", "HTML"}

# Finding common courses
result = student1.intersection(student2)

# Printing common courses
print(result)

# Output:
# {'Python', 'SQL'}

"""Explanation:
- intersection() finds elements that exist in both sets.
- Both students are learning "Python" and "SQL".
- Therefore, these two courses are returned."""

""" 29. Find Missing Products

# A shop has a list of required products and currently available products.
# required = {"Laptop", "Mouse", "Keyboard", "Monitor", "Printer"}
# available = {"Laptop", "Mouse", "Monitor"}
# Find which products are missing. """

# Creating a set of required products
required = {"Laptop", "Mouse", "Keyboard", "Monitor", "Printer"}

# Creating a set of available products
available = {"Laptop", "Mouse", "Monitor"}

# Finding products that are required but unavailable
res = required.difference(available)

# Printing missing products
print(res)

# Output:
# {'Keyboard', 'Printer'}

"""Explanation:
- difference() finds elements that exist in the first set but not in the second.
- "Keyboard" and "Printer" are required but not available.
- Therefore, these are the missing products."""

""" 30. Find Students Enrolled in Only One Course
 python_students = {"Ram", "Sita", "Hari", "Gita"}
 sql_students = {"Sita", "Hari", "Ravi", "Mina"}
 Find students who are enrolled in exactly one of these two courses. """

# Creating sets of students enrolled in each course
python_students = {"Ram", "Sita", "Hari", "Gita"}
sql_students = {"Sita", "Hari", "Ravi", "Mina"}

# Finding students enrolled in exactly one course
res = python_students.symmetric_difference(sql_students)

# Printing the result
print(res)

# Possible output:
# {'Ram', 'Gita', 'Ravi', 'Mina'}

"""Explanation:
- symmetric_difference() returns elements that exist in either set but not both.
- "Sita" and "Hari" are excluded because they study both courses.
- "Ram", "Gita", "Ravi", and "Mina" study exactly one of the two courses."""

""" 31. Unique Word Counter

 Given a sentence:
 sentence = "python is easy and python is powerful"
 Convert the sentence into a set of unique words and display the total number of unique words. """

# Creating a sentence
sentence = "python is easy and python is powerful"

# Splitting the sentence into individual words
words = sentence.split()

# Converting the words into a set
unique_words = set(words)

# Counting unique words
print(len(unique_words))

# Output:
# 5

"""Explanation:
- split() separates the sentence into individual words using spaces.
- set(words) removes duplicate words.
- len() counts the unique words."""


""" Section 6: Python Set Interview Questions
 Interview preparation
 These are conceptual questions. Try explaining them in your own words as if you were answering an interviewer."""

"""32. What is a set in Python? Explain its main characteristics.

Answer:

    A set is a built-in Python data type used to store multiple unique elements in a single variable.

    Main characteristics:
    1. Unordered: Sets do not maintain a fixed order.
    2. Unique elements: Sets automatically remove duplicate values.
    3. Mutable: We can add or remove elements after creating a set.
    4. No indexing: We cannot access elements using indexes.
    5. Different data types: Sets can contain strings, integers, floats, and other hashable values.
    6. Hashable elements: Set elements must be hashable, so lists and dictionaries cannot be stored directly inside a set.
    
    ##  Example
     
    # Creating a set
    fruits = {"Apple", "Banana", "Apple", "Mango"}

    # Printing the set
    print(fruits)

    # Possible output:
    # {'Apple', 'Banana', 'Mango'}

    Explanation: The duplicate "Apple" is automatically removed."""

"""
    33. What is the difference between a list, tuple, and set?

    Answer:

    A list, tuple, and set are Python data types used to store multiple elements, but they have different characteristics.
    
    Characteristics	|   List	|   Tuple	|   Set
    ========================================================
    Syntax	        |   []	    |   ()	    |   {}
    Ordered	        |   Yes	    |   Yes	    |   No
    Mutable	        |   Yes	    |   No	    |   Yes
    Duplicates	    |   Allowed	|   Allowed	|   Not allowed
    Indexing	    |   Yes	    |   Yes	    |   No
    
    Example:
    
    # List
    fruits = ["Apple", "Banana", "Apple"]

    # Tuple
    colors = ("Red", "Blue", "Red")

    # Set
    numbers = {10, 20, 10}

    print(fruits)
    print(colors)
    print(numbers)

    # Output:
    # ['Apple', 'Banana', 'Apple']
    # ('Red', 'Blue', 'Red')
    # {10, 20}
    
    Explanation:
    - List: Used when we need an ordered collection that can be modified.
    - Tuple: Used when we need an ordered collection that should not be modified.
    - Set: Used when we need unique elements without maintaining positional order.
    """

"""34. What is the difference between remove() and discard()?

    Answer:

    Both remove() and discard() are set methods used to remove elements from a set.

    The main difference is how they behave when an element does not exist.

    Method	    |   Element exists	    |   Element does not exist
    ==================================================================
    remove()	|   Removes the element	|   Raises KeyError
    discard()	|   Removes the element	|   Does nothing

    Example:

    # Creating a set
    numbers = {10, 20, 30, 40}

    # Removing an existing element
    numbers.remove(20)

    # Discarding a non-existing element
    numbers.discard(50)

    # Printing the set
    print(numbers)

    # Output:
    # {10, 30, 40}

    Explanation:
    - remove(20) removes 20 from the set.
    - discard(50) does nothing because 50 does not exist.
    - No error occurs when using discard() for a missing element.
"""

"""35. What is the difference between a regular set and a frozenset? Why would you use a frozenset?
    Answer:

    A regular set is mutable, meaning we can add or remove elements. A frozenset is immutable, meaning we cannot modify it after creation.

    Characteristics	    |   Set	    |   Frozenset
    ====================================================
    Mutable	            |   Yes	    |   No
    Add elements	    |   Yes	    |   No
    Remove elements	    |   Yes	    |   No
    Duplicates	        |Not allowed|	Not allowed
    Hashable	        |No	        |   Yes
    Example:

    # Creating a regular set
    numbers = {10, 20, 30}

    # Adding an element
    numbers.add(40)

    # Creating a frozenset
    fixed_numbers = frozenset([10, 20, 30])

    # Printing both
    print(numbers)
    print(fixed_numbers)

    # Possible output:
    # {10, 20, 30, 40}
    # frozenset({10, 20, 30})

    Explanation:
    - set() creates a mutable set.
    - frozenset() creates an immutable set.
    - A frozenset cannot use methods such as add() or remove().
    - Frozensets are hashable, so they can be used as dictionary keys or as elements inside another set.

    #   Why use frozenset?

    We use frozenset when we want to store unique elements but prevent accidental modifications.
    """