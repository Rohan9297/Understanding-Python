# check the input number is perefct numbe or not
number=int(input("enetr the number to check the given number is perfect or not:"))
i=1
is_perfect_number=False
while i*i<=number:
    if i*i==number:
        is_perfect_number=True
    i+=1

if is_perfect_number:
    print(f"{number} is perfect square number")
else:
    print(f"{number} is not perfect number")    
        