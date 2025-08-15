# Sample string
test_str = "Hello123"

# 1. Length of the string
print("Length of string:", len(test_str))

# 2. Check if the string contains only digits
print("Is the string all digits?", test_str.isdigit())

# 3. Check if the string is all uppercase or all lowercase
print("Is the string all uppercase?", test_str.isupper())
print("Is the string all lowercase?", test_str.islower())

# 4. Reversing the string
print("Reversed string:", test_str[::-1])

# 5. Slicing the string
print("First 5 characters:", test_str[:5])
print("Last 3 characters:", test_str[-3:])
print("Characters from index 1 to 4:", test_str[1:5])

# 6. Concatenating another string
additional_str = "World"
concatenated_str = test_str + additional_str
print("Concatenated string:", concatenated_str)

# 8. Replace part of the string
replaced_str = test_str.replace("Hello", "Hi")
print("String after replacement:", replaced_str)

# 9. Uppercase, lowercase, and title case
print("Uppercase:", test_str.upper())
print("Lowercase:", test_str.lower())
print("Title case:", test_str.title())

# 10. Counting occurrences of a character or substring
print("Count of 'l' in string:", test_str.count("l"))

# 11. Split and join string
split_str = test_str.split("o")
print("String split by 'o':", split_str)
joined_str = "-".join(split_str)
print("Joined string with '-':", joined_str)

# 12. Find index of a substring
index = test_str.find("123")
print("Index of '123' in string:", index)

# 13. Check if alphabetic, alphanumeric, or contains spaces
print("Is alphanumeric?", test_str.isalnum())
print("Is alphabetic?", test_str.isalpha())
print("Is whitespace only?", test_str.isspace())

# 14. Removing characters (delete) by replacement
removed_char_str = test_str.replace("l", "")
print("String after removing 'l':", removed_char_str)

# 15. Starts with and ends with specific substrings
print("Does the string start with 'Hello'?", test_str.startswith("Hello"))
print("Does the string end with '123'?", test_str.endswith("123"))

# 18. Swap case of the string
print("Swapped case:", test_str.swapcase())
