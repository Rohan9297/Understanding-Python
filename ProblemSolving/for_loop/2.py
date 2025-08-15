#  Write a program that asks the user for a number N and
#  displays the sum of all numbers from 1 to N

N=int(input("enter the number:"))
sum=0
for i in range(0,N+1):
    sum+=i
    print(f"{sum}+{i+1}={sum}")    
