# here we explore the static nad class method 

class Example:
    class_attr = "shared"

    def __init__(self, value):
        self.instance_attr = value

    @staticmethod
    def static_method():
        return "This is a static method."

    @classmethod
    def class_method(cls):
        return f"Class attribute: {cls.class_attr}"


example=Example(2)       
print(example.static_method())
print(Example.class_attr)
print(example.class_method())