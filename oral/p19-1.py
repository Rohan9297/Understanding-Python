# demostrate simple arithmetic operation using simple function and lambda function

# first we preform using function 

    
# def add(num1):
#     return lambda a: a*num1
# variable1=add(num1=100)
# variable2=add(num1=1)
# print(variable1(10))


# number=[1,2,3,4,]
# number.append("rohan")
# print(number)

# num1=int(input("enter the first number"))
# num2=int(input("enter the second number"))
# # num13=int(input("enter the first number"))

# maximum=max(num1,num2)

# print(maximum)

adding=lambda num1,num2:num1+num2 # type: ignore
print(adding(10,20))

def factorial(number):
    factorialof_number=1
    for i in range(1,number+1):
        factorialof_number*=i
    print(factorialof_number)    


factorial(4)    