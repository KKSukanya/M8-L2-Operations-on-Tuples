# 1) Create different types of tuples

# Empty tuple
empty_tuple = ()

# Tuple of integers
int_tuple = (10, 20, 30, 40)

# Tuple with mixed data types
mixed_tuple = ("Sukanya", 22, 5.5, True)

# Nested tuple (contains string and list inside)
nested_tuple = ("Hello", [1, 2, 3], (100, 200))


# 2) Access tuple elements using indexing
print("First element:", int_tuple[0])
print("Last element:", int_tuple[-1])


# 3) Access elements inside a nested tuple

# Access a character from a string inside the tuple
print("Character from string:", nested_tuple[0][1])  # 'e' from "Hello"

# Access a value from a list inside the tuple
print("Value from list:", nested_tuple[1][2])  # 3


# 4) Slice the tuple
print("Sliced tuple:", int_tuple[1:3])  # elements from index 1 to 2


# 5) Iterate through the tuple
print("Iterating through tuple:")
for item in mixed_tuple:
    print("Element:", item)