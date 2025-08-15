# Divide by zero exception
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# Name error exception
try:
    print(value)
except NameError:
    print("Error: Variable 'value' is not defined.")
