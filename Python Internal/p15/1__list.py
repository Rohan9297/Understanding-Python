# Create a list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Access elements
print("First element:", numbers[0])
print("Last element:", numbers[-1])

# Length of the list
print("Length of the list:", len(numbers))

# Sum, Max, Min
print("Sum:", sum(numbers))
print("Max:", max(numbers))
print("Min:", min(numbers))

# Adding elements
numbers.append(11)  # Add at the end
print("After appending 11:", numbers)

numbers.insert(0, 0)  # Add at specific position
print("After inserting 0 at the start:", numbers)

# Removing elements
numbers.remove(5)  # Remove specific value
print("After removing 5:", numbers)

popped_element = numbers.pop()  # Remove and return last element
print("Popped element:", popped_element)
print("After popping the last element:", numbers)

# Finding index of an element
index_of_7 = numbers.index(7)
print("Index of 7:", index_of_7)

# Counting occurrences of an element
count_of_2 = numbers.count(2)
print("Count of 2:", count_of_2)

# Sorting the list
numbers.sort()
print("Sorted list:", numbers)

# Reversing the list
numbers.reverse()
print("Reversed list:", numbers)


# Iterating through the list
print("Elements in the list:")
for num in numbers:
    print(num)
