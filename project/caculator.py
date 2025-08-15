import os
def calculator(num1,num2,op_value):
    if op_value=="+":
        return num1+num2
    elif op_value=="-":
        return num1-num2
    elif op_value=="*":
        return num1*num2
    elif op_value=="/":
        return num1/num2
operator={
    "addition": "+" ,
    "substraction": "-",
    "multiplication":'*',
    "division":"/"
}
def again_do():
    first_number=int(input("enter the first number:"))
    continue_flag=True
    while continue_flag:
        for symbol in operator.values():
            print(symbol)

        ope_value=input("pick the operator:")
        second_number=int(input("enter the second number:"))
        output=calculator(first_number,second_number,ope_value)
        print(output)

        should_continue=input("further you wnat to continue calculation: ").lower()
        if should_continue=="yes":
            first_number=output
        elif should_continue=="n":
            continue_flag=False
            
        else:
            continue_flag=False
            

again_do()
