n = int(input("Enter a positive integer: "))
if n > 0:
    average = sum(range(1, n + 1)) / n
    print("Average of first", n, "natural numbers is:", average)
else:
    print("Please enter a positive integer.")
