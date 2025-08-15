# Initialize an empty list
my_list = []

# Insert an element at a specific position
my_list.insert(0, 10)     # Inserts 10 at index 0
print("After insert:", my_list)

# Remove a specific element
my_list.append(20)
my_list.remove(10)        # Removes 10 from the list
print("After remove:", my_list)

# Append an element at the end
my_list.append(30)        # Appends 30
print("After append:", my_list)

# Get the length of the list
print("Length of list:", len(my_list))

# Pop the last element
my_list.pop()             # Pops the last element
print("After pop:", my_list)

# Clear all elements from the list
my_list.clear()           # Clears the list
print("After clear:", my_list)
