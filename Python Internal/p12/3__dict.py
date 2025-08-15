# 6. Operations on Dictionaries

def dictionary_operations():
    # Initialize a dictionary
    my_dict = {'name': 'Alice', 'age': 25, 'city': 'New York'}
    
    print("Original Dictionary:", my_dict)
    
    # a. Adding a new entry into the dictionary
    my_dict['email'] = 'alice@example.com'
    print("\nDictionary after adding new entry:", my_dict)
    
    # b. Sorting items in the dictionary by keys
    sorted_dict = dict(sorted(my_dict.items()))
    print("\nDictionary sorted by keys:", sorted_dict)
    
    # c. Looping over dictionary items
    print("\nLooping over dictionary items:")
    for key, value in my_dict.items():
        print(f"{key}: {value}")
    
    # d. Returning key-value of dictionary
    def get_dict_entry(dictionary, key):
        if key in dictionary:
            return key, dictionary[key]
        else:
            return "Key not found."
    
    print("\nReturning key-value pairs:")
    print(get_dict_entry(my_dict, 'name'))  # Should return ('name', 'Alice')
    print(get_dict_entry(my_dict, 'country'))  # Should return "Key not found."

# Run the program
dictionary_operations()
