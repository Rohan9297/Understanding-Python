#numeric type
intInput = int(input("Enter the integer: "))
floatInput = float(input("Enter the float: "))
print(f"Numeric type: {type(intInput)} : {intInput}")
print(f"Numeric type: {type(floatInput)} : {floatInput}")

#text type
stringInput = input("Enter the the string: ");
print(f"Text type: {type(stringInput)} : {stringInput}")

#boolean type
boolInput = True
boolInput_2 = False
print(f"Boolean type: {type(boolInput)} : {boolInput}")
print(f"Boolean type: {type(boolInput_2)} : {boolInput_2}")

#sequence type
list1 = [1, 2, "Yeah", True]
print(f"Sequence Type : {type(list1)} : {list1}")

tuple1 = (1, 2, "Buddy")
print(f"Sequence Type : {type(tuple1)} : {tuple1}")


