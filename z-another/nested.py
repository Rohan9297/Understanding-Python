# number=int(input("enter the number : "))

# if number>0 :
#     if number%2==0:
#         print("number is positive and even:")
#     else:
#         print("entered number is positive and odd:")
# elif number<0:
#     if number>-10 :
#         print("the given number is negative and greater than-10 ")
#     elif number<-10:
#         print("the entered number is negative and less than the -10")
#     else:
#         print("number is negative and equal to -10")

# else:
#     print("ented no is eqaul to zero")

#hard problem on the nested conditional statement
age=int(input("enter the age\n:"))
day=input("enter the day:").lower()
weekends = ["saturday","sunday"]
is_birthday= input("it is your birthday? (yes or no)").lower()=="yes"
price=0
if age<=12:
    if day in weekends:
     price=15
    else : 
        print("ticket pirc is $10")
elif 13<=age<=18:
     if day in weekends:
       price=20
     else : 
        print("ticket pirc is $15")
else:
     print("ticket price for adult is $25")  
if is_birthday =="yes":
   price*=0.5
   print(f"your ticket price is ${price:.2f}")
     
