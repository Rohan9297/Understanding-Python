class Person:
    # Constructor to initialize the attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method to display the person's information
    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Creating an object of the class
person1 = Person("Alice", 30)

# Accessing the method using the object
person1.display_info()
