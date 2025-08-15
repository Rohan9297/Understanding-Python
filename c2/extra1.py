#Sum of digits of given number
num=int(input("Enter a number:"))
sum_of_digits=0

while(num>0):
    digit=num%10
    sum_of_digits+=digit
    num=num//10
print("Sum of digits is:",sum_of_digits)

#Enter a number and countdown to 0
num=int(input("Enter a number:"))

while num>=0:
    print(num)
    num=num-1
print("Countdown completed")

#Leap year or not
year=int(input("Enter a year:"))
if(year%4==0 and year%100!=0)or(year%400==0):
    print("{year} is a leap year")
else:
     print("{year} is not a leap year")

#Sum of numbers from m to n
     

















     
    
