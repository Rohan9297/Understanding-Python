def avg():
    sum = 0
    for i in range(1, 11):
        sum = sum+i; 
    return [sum, sum/10]

average = avg()
print(f"sum = {average[0]}\naverage = {average[1]}")

number=int(input("enter number :"))
addition=sum(range(number+1))
print(addition)
average=addition/number