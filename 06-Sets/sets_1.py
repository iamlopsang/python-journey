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

