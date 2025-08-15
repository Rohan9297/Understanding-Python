def perform_operations(x, y):
    add = (lambda a, b: a + b)(x, y)
    sub = (lambda a, b: a - b)(x, y)
    mul = (lambda a, b: a * b)(x, y)
    div = (lambda a, b: a / b if b != 0 else "Cannot divide by zero")(x, y)
    return f"Add: {add}, Sub: {sub}, Mul: {mul}, Div: {div}"

print(perform_operations(10, 2))
