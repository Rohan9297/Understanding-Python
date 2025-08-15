# Creating a tuple
my_tuple = (1, 2, 3, 4, 5)

# Accessing elements
print("First element:", my_tuple[0])
print("Last element:", my_tuple[-1])

# Slicing
print("Elements from index 1 to 3:", my_tuple[1:4])

# Length of the tuple
print("Length of tuple:", len(my_tuple))

# Concatenation
new_tuple = my_tuple + (6, 7)
print("Concatenated tuple:", new_tuple)

# Repetition
repeated_tuple = my_tuple * 2
print("Repeated tuple:", repeated_tuple)

# Checking for an element
print("Is 3 in the tuple?", 3 in my_tuple)

# Iterating through tuple
print("Elements in the tuple:")
for element in my_tuple:
    print(element)

# Finding index of an element
print("Index of 4:", my_tuple.index(4))

# Counting occurrences of an element
print("Count of 2:", my_tuple.count(2))

# Tuple methods: Only 'count' and 'index' are available as tuples are immutable
