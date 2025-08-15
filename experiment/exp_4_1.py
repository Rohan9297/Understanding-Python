#write the programe to find the facorial of the given number

def factorial(number):
    first=1
    for num in range(1,number+1):
       first=first*num
       print(first)   
    return first

number=int(input("enter the number "))
result=factorial(number)
print(f"factorial of the number is {result}")
