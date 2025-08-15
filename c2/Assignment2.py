#Program to convert lowercase to uppercase and vise-versa

char=input("Enter a character:")

if char.islower():
    char=char.upper()
else:
    char=char.lower()
print("Converted character:",char)

#Program to Find the largest number among three numbers

num1=float(input("Enter the firt number:"))
num2=float(input("Enter the second number:"))
num3=float(input("Enter the third number:"))

if(num1>=num2)and(num1>=num3):
    largest=num1
elif(num2>=num1)and(num2>=num3):
    largest=num2
else:
    largest=num3
print("Largest number is:",largest)

#Program to display days of week corr. to a number using if-elif-else

day_num=int(input("Enter any number(1-7):"))

if day_num==1:
    print("Monday")
elif day_num==2:
    print("Tuesday")
elif day_num==3:
    print("Wednesday")
elif day_num==4:
    print("Thrusday")
elif day_num==5:
    print("Friday")
elif day_num==6:
    print("Saturday")
elif day_num==7:
    print("Sunday")
else:
    print("Invalid number!!Please enter the number from 1 to 7")






