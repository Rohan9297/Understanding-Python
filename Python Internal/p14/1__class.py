class SimpleClass:
    def __init__(self, attribute):
        self.attribute = attribute
    
    def display(self):
        print("Attribute value:", self.attribute)

# Example usage
obj = SimpleClass("Example Value")
obj.display()
