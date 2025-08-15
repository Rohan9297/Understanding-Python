class Value(Exception):
    pass
try:
    num = int(input("Enter a positive number: "))
    if num < 0:
        raise Value("Number is not positive.")
    print("You entered a positive number:", num)
except Value as e:
    print(e)
