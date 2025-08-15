class Parent:
    def parent_method(self):
        print("This is the parent method.")

class Child(Parent):
    def child_method(self):
        print("This is the child method.")

# Example usage
child = Child()
child.parent_method()
child.child_method()
