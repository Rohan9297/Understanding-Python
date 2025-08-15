class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def __str__(self):
        return str(self.value)

num1, num2 = Number(8), Number(12)
result = num1 + num2
print("Result of overloaded addition:", result)
