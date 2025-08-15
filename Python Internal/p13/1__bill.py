def calculate_bill(quantity, value, discount, tax):
    total = quantity * value
    total -= total * (discount / 100)
    total += total * (tax / 100)
    return total

quantity = int(input("Enter quantity: "))
value = float(input("Enter value of the item: "))
discount = float(input("Enter discount percentage: "))
tax = float(input("Enter tax percentage: "))

print("Total Bill Amount:", calculate_bill(quantity, value, discount, tax))
