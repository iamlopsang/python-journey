"""7. Set Intersection:

    In Python, intersection means finding the common elements that exist in two or more sets.
    Python provides two ways to perform intersection:
    1. intersection() method
    2. & operator"""

"""a. intersection() Method:

    The intersection() method returns a new set containing only the elements that are common to both sets.

    Syntax:
        set1.intersection(set2)
        """

##  Example:

# Creating two sets
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

# Finding common elements
result = set1.intersection(set2)

# Displaying the result
print(result)

## output:

{30, 40}

"""Explanation:
- intersection() compares the elements of both sets.
- 30 and 40 exist in both sets.
- Only common elements are included in the result.
- The original sets remain unchanged."""

"""b. & Intersection Operator:

    Python also provides the & operator to find common elements between sets.
    It works exactly like the intersection() method.

        Syntax:
            result = set1 & set2"""

##  Example:

# Creating two sets
set1 = {"apple", "banana", "orange"}
set2 = {"banana", "orange", "mango"}

# Finding common elements
result = set1 & set2

# Displaying the result
print(result)

## output:

{'banana', 'orange'}

"""Explanation:
- & compares both sets.
- "banana" and "orange" exist in both sets.
- Only those common elements are returned.
- The original sets remain unchanged."""

"""c. Intersection of Multiple Sets:

    You can also find common elements among three or more sets using intersection().
"""

##  Example:

# Creating three sets
set1 = {10, 20, 30, 40}
set2 = {20, 30, 50, 60}
set3 = {20, 30, 70, 80}

# Finding common elements
result = set1.intersection(set2, set3)

# Displaying the result
print(result)

## output:

{20, 30}

"""Explanation:
- Python compares all three sets.
- 20 and 30 exist in every set.
- Only elements common to all three sets are returned."""

"""8. Set Difference:

    In Python, set difference means finding elements that exist in one set but not in another set.

    Python provides two ways to perform set difference:
    1. difference() method
    2. - operator"""

"""a. difference() Method:

    The difference() method returns a new set containing elements that exist in the first set but not in the second set.

    Syntax:
        set1.difference(set2)"""

##  Example:

# Creating two sets
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

# Finding the difference
result = set1.difference(set2)

# Displaying the result
print(result)

##  output:

{10, 20}

"""Explanation:
- difference() compares set1 with set2.
- 10 and 20 exist in set1 but not in set2.
- 30 and 40 are excluded because they exist in both sets.
- The original sets remain unchanged."""

"""b. - Difference Operator:

    Python also provides the - operator to perform set difference.
    It works exactly like the difference() method.

    Syntax:
        result = set1 - set2"""

##  Example:

# Creating two sets
set1 = {"apple", "banana", "orange"}
set2 = {"banana", "mango"}

# Finding the difference
result = set1 - set2

# Displaying the result
print(result)

## output:

{'apple', 'orange'}

"""Explanation:
- "apple" and "orange" exist in set1 but not in set2.
- "banana" is excluded because it exists in both sets.
- "mango" is not included because it belongs only to set2."""

"""c. Difference Between A - B and B - A:

    Important: Set difference is directional. Changing the order of sets can change the result.
"""
##  Example:

# Creating two sets
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

# Finding A - B
print(A - B)

# Finding B - A
print(B - A)

## output:

{10, 20}
{50, 60}

"""Explanation:
- A - B returns elements that exist in A but not in B.
- B - A returns elements that exist in B but not in A.
- The common elements (30 and 40) are excluded from both results."""

"""d. Difference with Multiple Sets:

    The difference() method can compare one set against multiple other sets."""

## Example:

# Creating three sets
A = {10, 20, 30, 40, 50}
B = {20, 30}
C = {40, 50}

# Finding the difference
result = A.difference(B, C)

print(result)

## output:

{10}

"""Explanation:
- Python removes elements from A that appear in either B or C.
- 20, 30, 40, and 50 are removed.
- Only 10 remains."""

"""
    9. Symmetric Difference:

    In Python, symmetric difference returns elements that exist in either of two sets, but not in both.
    In simple words, it returns all unique elements and excludes common elements.

    Python provides two ways to perform symmetric difference:
    1. symmetric_difference() method
    2. ^ operator"""

"""a. symmetric_difference() Method:

    The symmetric_difference() method returns a new set containing elements that are present in either set, but not in both.

    Syntax:
        set1.symmetric_difference(set2)"""

## Example:

# Creating two sets
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

# Finding symmetric difference
result = set1.symmetric_difference(set2)

# Displaying the result
print(result)

## output:

{10, 20, 50, 60}

"""Explanation:
- 10 and 20 exist only in set1.
- 50 and 60 exist only in set2.
- 30 and 40 are excluded because they exist in both sets.
- The original sets remain unchanged."""

"""b. ^ Symmetric Difference Operator:

    Python also provides the ^ operator to perform symmetric difference.
    It works like the symmetric_difference() method.

    Syntax:
        result = set1 ^ set2"""

## Example:

# Creating two sets
set1 = {"apple", "banana", "orange"}
set2 = {"banana", "mango", "grapes"}

# Finding symmetric difference
result = set1 ^ set2

# Displaying the result
print(result)

## output:

{'apple', 'orange', 'mango', 'grapes'}

"""Explanation:
- "apple" and "orange" exist only in set1.
- "mango" and "grapes" exist only in set2.
- "banana" is excluded because it exists in both sets.
- The original sets remain unchanged."""

"""c. Difference Between Set Difference and Symmetric Difference:

    Set Difference	                                |   Symmetric Difference
    --------------------------------------------------------------------------------------------------------
    Finds elements in one set but not the other.	|   Finds elements in either set but not both.
    Uses difference() or -.	                        |   Uses symmetric_difference() or ^.
    Direction matters.	                            |   The order of the two sets does not affect the result."""

##  Example:

A = {10, 20, 30}
B = {20, 30, 40}

# Set difference
print(A - B)

# Symmetric difference
print(A ^ B)

## output:

{10}
{10, 40}

"""10. Set Relationships:

    In Python, set relationship methods are used to check the relationship between two sets.

    Python provides three important methods:
    1. issubset()
    2. issuperset()
    3. isdisjoint()"""

"""a. issubset() Method:

    The issubset() method checks whether all elements of one set exist in another set.
    A set is called a subset if all its elements are also present in another set.

    Syntax:
        set1.issubset(set2)"""

##  Example:

# Creating two sets
set1 = {10, 20}
set2 = {10, 20, 30, 40}

# Checking whether set1 is a subset of set2
print(set1.issubset(set2))

## output:

True

"""Explanation:
- set1 contains 10 and 20.
- Both elements also exist in set2.
- Therefore, set1 is a subset of set2.
- The method returns True."""

## Another example:

set1 = {10, 20, 50}
set2 = {10, 20, 30, 40}

print(set1.issubset(set2))

## output:

False

#   Here, 50 does not exist in set2, so set1 is not a subset of set2.

"""b. issuperset() Method:

    The issuperset() method checks whether a set contains all the elements of another set.
    A set is called a superset if it contains every element of another set.

    Syntax:
        set1.issuperset(set2)"""

##  Example:

# Creating two sets
set1 = {10, 20, 30, 40}
set2 = {10, 20}

# Checking whether set1 is a superset of set2
print(set1.issuperset(set2))

## output:

True

"""Explanation:
- set2 contains 10 and 20.
- Both elements exist in set1.
- Therefore, set1 is a superset of set2.
- The method returns True."""

## Another example:

set1 = {10, 20, 30}
set2 = {10, 20, 50}

print(set1.issuperset(set2))

## output:

False

#   Here, 50 does not exist in set1, so it is not a superset of set2.

"""c. isdisjoint() Method:

    The isdisjoint() method checks whether two sets have no common elements.
    - Returns True if the sets have no common elements.
    - Returns False if they share at least one element.
    Syntax:
        set1.isdisjoint(set2)"""

## Example:

# Creating two sets
set1 = {10, 20, 30}
set2 = {40, 50, 60}

# Checking whether sets have no common elements
print(set1.isdisjoint(set2))

## output:

True

"""Explanation:
- set1 contains 10, 20, and 30.
- set2 contains 40, 50, and 60.
- There are no common elements.
- Therefore, the method returns True."""

## Another example:

set1 = {10, 20, 30}
set2 = {30, 40, 50}

print(set1.isdisjoint(set2))

## output:

False

#   Here, both sets contain 30, so they are not disjoint.

"""d. Difference Between the Three Methods:

    Method	        |   What it checks
    ------------------------------------------------------------------------
    issubset()	    |   Whether all elements exist in another set.
    issuperset()	|   Whether a set contains all elements of another set.
    isdisjoint()	|   Whether two sets have no common elements."""

"""11. Copying Sets:

    In Python, you can create a copy of an existing set using the copy() method.
    Copying a set allows you to create another set with the same elements without directly modifying the original set."""

"""a. copy() Method:

    The copy() method creates a new set containing all the elements of the original set.

    Syntax:
        new_set = original_set.copy()"""

## Example:

# Creating an original set
fruits = {"apple", "banana", "orange"}

# Creating a copy
new_fruits = fruits.copy()

# Displaying both sets
print("Original:", fruits)
print("Copied:", new_fruits)

## output:

# Original: {'apple', 'banana', 'orange'}
# Copied: {'apple', 'banana', 'orange'}

"""Explanation:
- fruits.copy() creates a new set.
- All elements from fruits are copied into new_fruits.
- Both sets contain the same elements.
- However, they are separate set objects."""

"""b. Modifying the Copied Set:

    When you modify the copied set, the original set remains unchanged."""

##  Example:

# Creating an original set
numbers = {10, 20, 30, 40}

# Creating a copy
new_numbers = numbers.copy()

# Modifying the copied set
new_numbers.add(50)
new_numbers.remove(10)

# Displaying both sets
print("Original:", numbers)
print("Copied:", new_numbers)

##  output:

# Original: {10, 20, 30, 40}
# Copied: {20, 30, 40, 50}

"""Explanation:
- numbers.copy() creates an independent copy.
- new_numbers.add(50) adds 50 to the copied set.
- new_numbers.remove(10) removes 10 from the copied set.
- The original numbers set remains unchanged."""

"""c. Difference Between Copying and Assigning a Set:

    This is an important concept.
    When you assign one set variable to another, Python does not create a new set. Both variables refer
    to the same set object."""

##  Example: Using Assignment

# Creating an original set
numbers = {10, 20, 30}

# Assigning the original set
new_numbers = numbers

# Modifying the new variable
new_numbers.add(40)

# Displaying both variables
print("Original:", numbers)
print("New:", new_numbers)

##  output:

# Original: {10, 20, 30, 40}
# New: {10, 20, 30, 40}

"""Explanation:
- new_numbers = numbers does not create a copy.
- Both variables refer to the same set.
- Adding 40 through new_numbers also changes what you see through numbers."""

##  Example 2: Using copy()

# Creating an original set
numbers = {10, 20, 30}

# Creating an independent copy
new_numbers = numbers.copy()

# Modifying the copied set
new_numbers.add(40)

# Displaying both variables
print("Original:", numbers)
print("New:", new_numbers)

## output

# Original: {10, 20, 30}
# New: {10, 20, 30, 40}

"""Explanation:
- copy() creates a separate set object.
- Adding 40 affects only new_numbers.
- The original numbers set remains unchanged."""

"""d. Difference Between Assignment and copy():

    Assignment (=)	                            |   Copy (copy())
    ------------------------------------------------------------------------------------------
    Does not create a new set.	                |   Creates a new set.
    Both variables refer to the same object.	|   Each variable has a separate set object.
    Changes affect both variables.	            |   Changes to one set do not affect the other."""

"""12.  Frozensets:

    In Python, a frozenset is an immutable version of a set.
    It stores multiple unique elements, just like a regular set, but its elements cannot be added or removed after creation."""

"""a. Creating a Frozenset:

    You can create a frozenset using the frozenset() constructor.

    Syntax:
        frozenset(iterable)"""

##  Example 1:

# Creating a frozenset
numbers = frozenset({10, 20, 30, 40})

# Displaying the frozenset
print(numbers)

##  output:

frozenset({40, 10, 20, 30})

"""Explanation:
- frozenset() creates an immutable set.
- The elements are unique, so duplicates are automatically removed.
- The resulting frozenset cannot be modified.
You can also create a frozenset from a list or tuple"""

##  Example 2: 

# Creating a list
fruits = ["apple", "banana", "orange"]

# Converting the list into a frozenset
frozen_fruits = frozenset(fruits)

# Displaying the result
print(frozen_fruits)

##  output:

frozenset({'apple', 'banana', 'orange'})

"""b. Immutability of Frozensets:

    Unlike regular sets, frozensets cannot be modified after creation.

    You cannot use methods such as:
    - add()
    - update()
    - remove()
    - discard()
    - pop()
    - clear()"""

##  Example:

# Creating a frozenset
numbers = frozenset({10, 20, 30})

# Trying to add an element
numbers.add(40)

##  output:

#   AttributeError: 'frozenset' object has no attribute 'add'

"""Explanation:
- numbers is a frozenset.
- add() is not available for frozensets.
- Python raises an AttributeError because frozensets are immutable."""

"""c. Operations Supported by Frozensets:

    Although frozensets cannot be modified, you can perform several set operations on them.

    These include:
    - union()
    - intersection()
    - difference()
    - symmetric_difference()
    - issubset()
    - issuperset()
    - isdisjoint()"""

##  Example:

# Creating two frozensets
set1 = frozenset({10, 20, 30})
set2 = frozenset({20, 30, 40})

# Performing set operations
print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))
print(set1.symmetric_difference(set2))

##  output:

frozenset({40, 10, 20, 30})
frozenset({20, 30})
frozenset({10})
frozenset({40, 10})

"""Explanation:
- union() combines elements from both frozensets.
- intersection() finds common elements.
- difference() finds elements present in the first frozenset but not the second.
- symmetric_difference() finds elements that are not common to both.
These operations return new sets or frozensets without changing the original objects."""

"""d. Difference Between Set and Frozenset:

Set	                                    |   Frozenset
---------------------------------------------------------------------------------
Mutable.	                            |   Immutable.
Elements can be added or removed.	    |   Elements cannot be added or removed.
Uses {} or set().	                    |   Uses frozenset().
Cannot be used as a dictionary key.	    |   Can be used as a dictionary key.
Cannot be an element of another set.	|   Can be an element of another set."""

"""e.   Using Frozensets as Dictionary Keys:

    Regular sets are mutable, so they cannot be used as dictionary keys.
    Frozensets are immutable and hashable, so they can be used as dictionary keys."""

##  Example:

# Creating a frozenset
subjects = frozenset({"Python", "SQL"})

# Using frozenset as a dictionary key
courses = {
    subjects: "Data Analytics"
}

# Accessing the dictionary value
print(courses[subjects])

## output:

#   Data Analytics

"""Explanation:
- subjects is a frozenset containing two subjects.
- It is used as a dictionary key.
- "Data Analytics" is the value associated with that key.
- A regular set cannot be used in the same way because it is mutable and unhashable."""

"""13. Set Comprehensions:

    In Python, set comprehension is a shorter way to create a new set using an existing iterable, such as a list, tuple, or range.
    It allows you to create sets using a single line of code instead of writing a complete for loop.

    a. Basic Set Comprehension
    
        Syntax:
            {expression for item in iterable}

            Where:
                - expression — the value added to the new set.
                - item — represents each element.
                - iterable — the collection being looped through.
    """

## Example:

# Creating a list
numbers = [10, 20, 30, 40]

# Creating a set using comprehension
new_numbers = {num for num in numbers}

# Displaying the set
print(new_numbers)

## output:

{40, 10, 20, 30}

"""Explanation:
- for num in numbers loops through each element in the list.
- num represents one element at a time.
- {num for num in numbers} creates a new set.
- Duplicate values, if present, are automatically removed."""

"""b. Set Comprehension with an Expression:

    You can perform calculations or transformations on each element while creating a set.
"""

##  Example:

# Creating a list
numbers = [1, 2, 3, 4, 5]

# Squaring each number
squares = {num ** 2 for num in numbers}

# Displaying the set
print(squares)

##  output:

{1, 4, 9, 16, 25}

"""Explanation:
- num ** 2 calculates the square of each number.
- The for loop processes every element.
- The calculated values are stored in a new set."""

"""c. Set Comprehension with an If Condition:

    You can use an if condition to filter elements while creating a set.

    Syntax:
        {expression for item in iterable if condition}"""

##  Example:

# Creating a list
numbers = [10, 15, 20, 25, 30, 35]

# Selecting even numbers
even_numbers = {num for num in numbers if num % 2 == 0}

# Displaying the set
print(even_numbers)

##  output:

{10, 20, 30}

"""Explanation:
- for num in numbers loops through each number.
- num % 2 == 0 checks whether the number is even.
- Only numbers satisfying the condition are added to the set.
- Odd numbers are excluded."""

"""d. Set Comprehension with String:

    You can also use set comprehension to process strings."""

##  Example:

# Creating a string
word = "programming"

# Extracting unique characters
characters = {char for char in word}

# Displaying the set
print(characters)

## output:

{'p', 'r', 'o', 'g', 'a', 'm', 'i', 'n'}

"""Explanation:
- for char in word loops through each character.
- Each character is added to the set.
- Repeated characters are automatically removed.
- Therefore, each character appears only once."""

"""e. Difference Between Set Comprehension and a For Loop:

    Both approaches can create sets, but set comprehension provides a shorter syntax."""

##  Example: Using a For Loop 

# Creating a list
numbers = [1, 2, 3, 4, 5]

# Creating an empty set
squares = set()

# Using a for loop
for num in numbers:
    squares.add(num ** 2)

print(squares)

##  Example: Using set comprehension

# Creating a list
numbers = [1, 2, 3, 4, 5]

# Creating a set using comprehension
squares = {num ** 2 for num in numbers}

print(squares)

## output for both

{1, 4, 9, 16, 25}

"""Explanation:
- The for loop requires an empty set and an add() method.
- Set comprehension performs the same operation in a single expression.
- Both produce the same result."""

"""14. Practical Applications of Python Sets:

    Python sets are useful in real-world programming when you need to store unique elements, remove duplicates, 
    find common items, or compare collections of data.
    
    a. Removing Duplicate Values from a List:

    Sets automatically remove duplicate elements. You can use this feature to remove duplicates from a list."""

##  Example:

# Creating a list with duplicate values
numbers = [10, 20, 30, 20, 40, 10, 50]

# Removing duplicates using set
unique_numbers = set(numbers)

# Displaying the result
print(unique_numbers)

## output:

{10, 20, 30, 40, 50}

"""Explanation:
- The original list contains duplicate numbers.
- set(numbers) converts the list into a set.
- Duplicate values are automatically removed.
- Only unique numbers remain."""

##  If you need the result as a list again:

unique_numbers = list(set(numbers))

print(unique_numbers)

## output:

[10, 20, 30, 40, 50]

"""Note: Converting a list into a set does not preserve the original order."""

"""b. Finding Common Interests Between People:

    Sets can help identify common interests between two or more people.
"""

##  Example:

# Creating sets of interests
person1 = {"Python", "Gaming", "Music", "Reading"}
person2 = {"Music", "Reading", "Travel", "Photography"}

# Finding common interests
common_interests = person1.intersection(person2)

# Displaying the result
print(common_interests)

##  output:

{'Music', 'Reading'}

"""Explanation:
- person1 and person2 contain different interests.
- intersection() finds elements that exist in both sets.
- Music and Reading are their common interests."""

"""c. Comparing Course Enrollments:

    Sets can help identify students who are enrolled in different courses."""

##  Example:

# Creating sets of students
python_students = {"Ram", "Sita", "Hari", "Gita"}
sql_students = {"Sita", "Hari", "Ravi", "Mina"}

# Finding students enrolled in both courses
both_courses = python_students & sql_students

# Finding students enrolled only in Python
python_only = python_students - sql_students

# Finding students enrolled only in SQL
sql_only = sql_students - python_students

# Displaying the results
print("Both courses:", both_courses)
print("Python only:", python_only)
print("SQL only:", sql_only)

##  output:

# Both courses: {'Sita', 'Hari'}
# Python only: {'Ram', 'Gita'}
# SQL only: {'Ravi', 'Mina'}

"""Explanation:
- & finds students enrolled in both courses.
- - finds students enrolled in one course but not the other.
- These operations make comparing course enrollments easier."""

"""d. Checking Unique Items in a Collection:

    Sets are useful when you want to identify how many different items exist in a collection."""

## Example:

# Creating a list of purchased products
products = ["Laptop", "Mouse", "Keyboard", "Mouse", "Laptop", "Monitor"]

# Finding unique products
unique_products = set(products)

# Counting unique products
print("Unique products:", unique_products)
print("Total unique products:", len(unique_products))

## output:

# Unique products: {'Laptop', 'Mouse', 'Keyboard', 'Monitor'}
# Total unique products: 4

"""Explanation:
- set(products) removes repeated product names.
- len(unique_products) counts the remaining unique elements.
- There are four different products."""

"""e. Finding Items That Are Not Available in Another Collection:

    Sets can help compare two collections and identify missing items."""

##  Example:

# Creating two sets
required_items = {"Laptop", "Mouse", "Keyboard", "Monitor"}
available_items = {"Laptop", "Mouse", "Monitor"}

# Finding missing items
missing_items = required_items - available_items

# Displaying the result
print("Missing items:", missing_items)

##  output:

# Missing items: {'Keyboard'}

"""Explanation:
- required_items contains everything needed.
- available_items contains everything currently available.
- required_items - available_items finds items that are missing.
- Keyboard is the only missing item."""

"""f. Checking Whether All Required Skills Are Available:

    You can use issubset() to check whether a person has all the required skills for a particular task or job."""

##  Example:

# Creating sets of skills
required_skills = {"Python", "SQL", "Excel"}
my_skills = {"Python", "SQL", "Excel", "Git", "HTML"}

# Checking required skills
if required_skills.issubset(my_skills):
    print("All required skills are available.")
else:
    print("Some required skills are missing.")

##  output:

#   All required skills are available.

"""Explanation:
- required_skills contains the skills needed.
- my_skills contains the skills currently available.
- issubset() checks whether every required skill exists in my_skills.
- Since all three skills are present, the condition returns True."""






