# Single Inheritance
class Parent:
    def parent_function(self):
        print("This is the parent class.")

class Child(Parent):
    def child_function(self):
        print("This is the child class.")

child_instance = Child()
child_instance.parent_function()
child_instance.child_function()

# Multiple Inheritance
class ClassA:
    def function_a(self):
        print("This is ClassA.")

class ClassB:
    def function_b(self):
        print("This is ClassB.")

class ClassC(ClassA, ClassB):
    def function_c(self):
        print("This is ClassC.")

class_c_instance = ClassC()
class_c_instance.function_a()
class_c_instance.function_b()
class_c_instance.function_c()
