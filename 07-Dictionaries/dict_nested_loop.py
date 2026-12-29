"""13. Nested Dictionaries:

    In Python, a nested dictionary is a dictionary that contains another dictionary as its value.
    It allows you to store related information in a structured way, especially when working with multiple records.
    For example, you can store information about multiple students, where each student has their own name, age, GPA, and course."""

"""a. Creating a Nested Dictionary:

    You can create a nested dictionary by placing dictionaries inside another dictionary."""

students = {
    "student1": {
        "name": "Ram",
        "age": 23,
        "GPA": 3.45
    },
    "student2": {
        "name": "Sita",
        "age": 22,
        "GPA": 3.80
    },
    "student3": {
        "name": "Hari",
        "age": 24,
        "GPA": 3.60
    }
}

print(students)

## output:

{
    'student1': 
    {'name': 'Ram', 
     'age': 23, 'GPA': 3.45}, 
     
     'student2': 
     {'name': 'Sita', 
      'age': 22, 'GPA': 3.8}, 
      
      'student3': 
      {'name': 'Hari', 
       'age': 24, 
       'GPA': 3.6
       }
       }

"""Explanation:
- students is the outer dictionary.
- "student1", "student2", and "student3" are the outer keys.
- Each outer key contains another dictionary.
- The inner dictionaries store each student's information."""

"""b. Accessing Items in a Nested Dictionary:

    You can access an item inside a nested dictionary by using the outer key first, followed by the inner key"""

students = {
    "student1": {
        "name": "Ram",
        "age": 23,
        "GPA": 3.45
    },
    "student2": {
        "name": "Sita",
        "age": 22,
        "GPA": 3.80
    }
}

print(students["student1"]["name"])
print(students["student2"]["GPA"])

## output:

# Ram
# 3.8

"""Explanation:
- students["student1"] accesses the first student's dictionary.
- ["name"] accesses the name inside that dictionary.
- students["student2"]["GPA"] accesses Sita's GPA."""

"""c. Changing Items in a Nested Dictionary:

    You can change an existing value inside a nested dictionary using its outer and inner keys."""

students = {
    "student1": {
        "name": "Ram",
        "age": 23,
        "GPA": 3.45
    },
    "student2": {
        "name": "Sita",
        "age": 22,
        "GPA": 3.80
    }
}

# Changing Ram's GPA
students["student1"]["GPA"] = 3.75

print(students["student1"])

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.75}

"""Explanation:
- students["student1"] accesses Ram's dictionary.
- ["GPA"] accesses his GPA.
- = 3.75 replaces the previous value of 3.45."""

"""d. Adding Items to a Nested Dictionary:

    You can add new key-value pairs inside an existing inner dictionary."""

students = {
    "student1": {
        "name": "Ram",
        "age": 23
    },
    "student2": {
        "name": "Sita",
        "age": 22
    }
}

# Adding a GPA to Ram's record
students["student1"]["GPA"] = 3.45

print(students["student1"])

## output:

{'name': 'Ram', 'age': 23, 'GPA': 3.45}

"""Explanation:
- students["student1"] accesses Ram's inner dictionary.
- ["GPA"] creates a new key.
- 3.45 becomes its value."""

"""You can also add an entirely new student:"""

students["student3"] = {
    "name": "Hari",
    "age": 24,
    "GPA": 3.60
}

print(students)

## output:

{
    'student1': 
    {'name': 'Ram', 
     'age': 23, 
     'GPA': 3.45}, 
     
     'student2': 
     {'name': 'Sita', 
      'age': 22}, 
      
      'student3': 
      {'name': 'Hari', 
       'age': 24, 
       'GPA': 3.6
       }
       }

"""e. Removing Items from a Nested Dictionary:

    You can remove an item from an inner dictionary using pop() or del."""

students = {
    "student1": {
        "name": "Ram",
        "age": 23,
        "GPA": 3.45
    }
}

# Removing GPA
students["student1"].pop("GPA")

print(students)

## output:

{'student1': {'name': 'Ram', 'age': 23}}

"""Explanation:
- students["student1"] accesses the inner dictionary.
- .pop("GPA") removes the GPA key-value pair.
- The remaining student information stays unchanged."""

"""f. Looping Through a Nested Dictionary:

    You can use nested for loops to access all the information inside a nested dictionary."""

students = {
    "student1": {
        "name": "Ram",
        "age": 23,
        "GPA": 3.45
    },
    "student2": {
        "name": "Sita",
        "age": 22,
        "GPA": 3.80
    }
}

for student_id, details in students.items():
    print(student_id)

    for key, value in details.items():
        print(key, ":", value)

    print()

## output:

"""student1
name : Ram
age : 23
GPA : 3.45

student2
name : Sita
age : 22
GPA : 3.8"""

"""Explanation:
- The outer loop accesses each student's ID and inner dictionary.
- student_id stores the outer key.
- details stores the inner dictionary.
- The inner loop accesses each key-value pair inside that dictionary.
- print() adds a blank line between student records."""

"""g. Nested Dictionaries with Multiple Levels:

    A dictionary can contain another dictionary, which can contain yet another dictionary."""

company = {
    "department": {
        "IT": {
            "employee": {
                "name": "Ram",
                "salary": 50000
            }
        }
    }
}

print(company["department"]["IT"]["employee"]["name"])
print(company["department"]["IT"]["employee"]["salary"])

## output:

# Ram
# 50000

"""Explanation:

Python accesses each level from the outside to the inside:
1. company["department"]
2. ["IT"]
3. ["employee"]
4. ["name"] or ["salary"]
Each key takes you one level deeper into the dictionary."""

"""Quick easy revision:

    Operation	                    |   Example
    ====================================================================================
    Create nested dictionary	    |   "students = {""student1"": {""name"": ""Ram""}}"
    Access inner value	            |   "students[""student1""][""name""]"
    Change inner value	            |   "students[""student1""][""name""] = ""Hari""
    Add inner item	                |   "students[""student1""][""GPA""] = 3.45"
    Remove inner item	            |   "students[""student1""].pop(""GPA"")"
    Loop through nested dictionary	|   for key, value in students.items():
    """