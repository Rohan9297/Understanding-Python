print("here are the addition  of the using the fibonaci series first 20 numbers:")
first_number=0
previous_sum=1
last_number=int(input("enter the number:"))
for i in range(first_number,last_number+1):
    next_sum=previous_sum+i
    previous_sum=next_sum 
print(f"fibonaci sum is :{next_sum}")



