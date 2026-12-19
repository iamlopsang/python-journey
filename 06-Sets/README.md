##  Python Chapter 06 — Sets

    ## About This Chapter:

    This chapter covers Python sets, one of the built-in data types used to store multiple unique items in a single variable. It explores set creation, accessing elements, adding and removing items, set operations, built-in set methods, frozensets, and different ways to work with set data.

##  Topics Covered:

    1. Creating Sets (sets.py):

    > Understanding sets and their characteristics,
    > Creating sets using curly braces {},
    > Creating empty sets using set(),
    > Creating sets with different data types,
    > Creating sets using the set() constructor,
    > Understanding unordered, mutable, and unique elements,
    > Understanding how sets automatically remove duplicate values.

    2. Accessing Set Items:

    > Understanding why sets do not support indexing,
    > Understanding why sets do not support slicing,
    > Accessing set elements using for loops,
    > Understanding how to work with unordered elements.

    3. Checking Items in Sets:

    > Checking whether an item exists using the in operator,
    > Checking whether an item does not exist using not in,
    > Using membership operators in if statements,
    > Understanding Boolean results of membership checks.

    4. Adding Set Items:

    > Adding a single element using add(),
    > Adding multiple elements using update(),
    > Adding elements from lists, tuples, and other sets,
    > Understanding the difference between add() and update().

    5. Removing Set Items:

    > Removing elements using remove(),
    > Removing elements using discard(),
    > Understanding the difference between remove() and discard(),
    > Removing arbitrary elements using pop(),
    > Removing all elements using clear(),
    > Deleting an entire set using del.

    6. Looping Through Sets:

    > Iterating through set elements using a for loop,
    > Understanding how to perform operations inside loops,
    > Using conditions to filter set elements,
    > Converting sets into lists to access elements using a while loop.

    7. Joining Sets:

    > Combining two or more sets using union(),
    > Combining sets using the | operator,
    > Adding elements from another set using update(),
    > Understanding the difference between union() and update().

    8. Set Intersection:

    > Finding common elements using intersection(),
    > Finding common elements using the & operator,
    > Finding common elements among multiple sets,
    > Understanding how intersection works with different sets.

    9. Set Difference:

    > Finding elements that exist only in the first set using difference(),
    > Using the - operator to perform set difference,
    > Understanding the difference between A - B and B - A,
    > Finding missing elements between two sets.

    10. Symmetric Difference:

    > Understanding symmetric difference,
    > Finding elements that exist in either set but not both,
    > Using symmetric_difference(),
    > Using the ^ operator,
    > Understanding the difference between difference() and symmetric_difference().

    11. Set Relationships:

    > Checking whether a set is a subset using issubset(),
    > Checking whether a set is a superset using issuperset(),
    > Checking whether two sets are disjoint using isdisjoint(),
    > Understanding relationships between different sets,
    > Working with Boolean results of set relationship methods.

    12. Copying Sets:

    > Creating an independent copy using copy(),
    > Understanding the difference between copying and assignment,
    > Understanding how changes affect original and copied sets,
    > Working with independent set copies.

    13. Frozensets:

    > Understanding frozensets and their characteristics,
    > Creating immutable sets using frozenset(),
    > Understanding the difference between set and frozenset,
    > Exploring supported frozenset operations,
    > Understanding why frozensets cannot be modified,
    > Using frozensets as dictionary keys and set elements.

    14. Set Comprehensions:

    > Understanding set comprehensions,
    > Creating sets using comprehension syntax,
    > Performing operations on elements using expressions,
    > Using conditions inside set comprehensions,
    > Removing duplicate results automatically through set comprehensions.

    15. Practical Applications of Sets:

    > Removing duplicate elements from lists,
    > Finding common courses between students,
    > Identifying missing products from collections,
    > Finding students enrolled in exactly one course,
    > Extracting unique words from sentences,
    > Counting unique elements using len(),
    > Applying set operations to solve real-world problems.

##  Exercises (exercises.py):

    > Practising set creation with different data types,
    > Creating empty sets and adding elements,
    > Removing duplicate values from collections,
    > Converting lists into sets,
    > Checking membership using in and not in,
    > Adding and removing elements using set methods,
    > Looping through sets using for and while loops,
    > Combining sets using union(),
    > Finding common elements using intersection(),
    > Finding unique elements using difference(),
    > Applying symmetric difference to compare sets,
    > Checking subset, superset, and disjoint relationships,
    > Understanding set copying and assignment,
    > Working with immutable frozensets,
    > Creating sets using set comprehensions,
    > Solving practical problems involving students, courses, products, and unique words,
    > Preparing for Python set-related interview questions.

##  What I Have Learned?

    > Creating sets and understanding their characteristics, including unordered, mutable, and unique elements.
    > Accessing and checking set elements using loops and membership operators.
    > Adding and removing elements using built-in set methods.
    > Understanding the differences between add(), update(), remove(), and discard().
    > Combining sets and finding common elements using union() and intersection().
    > Finding unique and uncommon elements using difference() and symmetric_difference().
    > Understanding set relationships using issubset(), issuperset(), and isdisjoint().
    > Copying sets and understanding the difference between assignment and independent copies.
    > Creating immutable collections using frozenset().
    > Using set comprehensions to create sets with expressions and conditions.
    > Applying set operations to solve practical problems involving duplicate removal, course comparisons, missing products, and unique word counting.

##  Purpose:

    To develop a strong foundation in Python set operations by understanding set characteristics, practising built-in methods, and applying different techniques to store unique elements, compare collections, remove duplicates, and solve real-world problems.

##  Folder Structure:

    06-sets/
    │
    ├── README.md
    ├── sets.py
    ├── sets_1.py
    └── exercises.py