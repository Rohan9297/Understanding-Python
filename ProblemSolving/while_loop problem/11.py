# calculating the factorial of given number:

num=int(input("enter the number"))
factorial=0
for number in range(1,num+1):
    factorial=num*(num-1)
    num-=1
    if num==0:
      pass
print(factorial)