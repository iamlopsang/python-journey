"""enumerate() — Loop with Index and Value:

The enumerate() function allows us to loop through a list while getting both the index and the value of each item."""

fruits = ["Apple", "Banana", "Orange"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

## output:

# 0 Apple
# 1 Banana
# 2 Orange

