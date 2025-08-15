# def is_leap(year):
   
    
#     # Write your logic here
   
#     if year % 400==0 and year % 4==0:
#         print(f"the given {year} is leap year ")
#     elif year % 100==0 and year % 400!=0:
#         return False# print(f"the given {year} is not leap year")
    
# year = int(input("enter the year :"))
# is_leap(year)
#  Write a Python function that accepts a string and counts the number of upper and lower case letters.
# Sample String : 'The quick Brow Fox'
# def count(case_letter):
#   upper_case=0
#   lower_case=0
#   for i in case_letter:
#     if i.isupper():
#       upper_case+=1
#     elif i.islower():
#       lower_case+=1
#   print(upper_case)
#   print(lower_case)
# accecp_string=input("enter the string:")
# count(accecp_string)


#  Write a Python program to print the even numbers from a given list.
# Sample List : [1, 2, 3, 4, 5, 6, 7, 8, 9]
# Expected Result : [2, 4, 6, 8]

# def even(number):
#     list2=[]
#     for i in number:
#         if i % 2==0:
#           list2.append(i)
#     print(list2)
# list1=[1, 2, 3, 4, 5, 6, 7, 8, 9]
# even(list1)

# . Write a Python function that takes a list and returns a new list with distinct elements from the first list.
# Sample List : [1,2,3,3,3,3,4,5]
# Unique List : [1, 2, 3, 4, 5]

# def new_list(num):
#    new=[]
#    for i in num:
#       if i not in new:
#         new.append(i)
#    return new   
# list1=[1,2,3,3,3,3,4,5]        
# print(new_list(list1))         


def perfect_num(number):
    sum_of_divisor=0
    for i in range(1,number):
        if number%i==0:
            sum_of_divisor+=i
    if   sum_of_divisor==number:       
     print(f"{number} is perfect number")
    else:
       print(f"{number} is not perfect number")

    return perfect_num
num=int(input("enter the number:"))            
print(perfect_num(num))            