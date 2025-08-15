import math
# # coding xersie on args and kwargs:
# def can_nedd_to_paint(*value):
#     c=7
#     total_can_need=(value[0]*value[1])/c
#     print(f"total can neded is : {total_can_need}")
# can_nedd_to_paint(10,20) 

# def can_cal(h,w,coverage):
#     area=h*w
#     print(f"total wall area is {area}")
#     total_can_need=math.ceil(area/coverage)
#     print(f"you need {total_can_need} can for paint")
# height=int(input("enter the height of the wall in meter :"))
# width=int(input("enter the width of the wall in meter:"))
# cover=7
# can_cal(h=height,w=width,coverage=cover)

# write down a programe where the numbe is prime number or not
import math
numbe=int(input("enter the number:"))    
def number(num):
    is_prime=False
    for i in range(2,math.ceil(num)):
        if num%i==0:
            print("the given numbe is not a prime number:")
    if is_prime:
     print(f"{num} is prime number")    
number(numbe)
