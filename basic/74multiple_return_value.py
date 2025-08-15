import statistics
def mean_median_mode(list1):
    return [statistics.mean(list1),statistics.median(list1),statistics.mode(list1)]
me,mo,md=mean_median_mode([3,5,6,7,8,9,10]) 
print(f"{me,mo,md}")


def add(a,b):
    if a==0 and b==0:
        return "you have entered both number 0"
    else:
        return a+b
num1=int(input("enter the first number:"))    
num2=int(input("enter the second number"))
result=add(num1,num2)
print(result)