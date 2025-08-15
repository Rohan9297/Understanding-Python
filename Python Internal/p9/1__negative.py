try:
    number = float(input("Enter a number: "))
    if number >= 0:
        print("The number is:", number)
    else:
        raise ValueError("Negative numbers are not allowed.")
except ValueError as e:
    print("Error:", e)
