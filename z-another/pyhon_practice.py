# n=6
# for i in range(n):
#     for j in range(i,n):
#         print(" ",end=" ")
#     for j in range(i-1):
#         print("*",end=" ")
#     for j in range(i):
#         print("*",end=" ")                 
#     print()

# num1=int(input("enter number"))
# num2=int(input("enter number"))
# add=sum(range(num1,num2))
# print(add)
# 
# try:
#    num1=int(input("enter number"))
#    num2=int(input("enter number"))
#    result=num1/num2
# except Exception as e:
#    print(f"an error occur is {e}\n try denominator with other number")   


# from datetime import datetime

# today_date=datetime.now()
# print(today_date)
# print(today_date.year)
# print(today_date.month)
# print(today_date.day)

# original_list=["rohan",45,67,89,35,67,"prathmesh"]
# reversed_list=[]

# for item in original_list[::-1]:
#     reversed_list.append(item)
# print(original_list)    
# print(reversed_list)

# original_list=["rohan",45,67,89,35,67,"prathmesh"]
# for item in original_list:
#     print(item,end=",")

# original_list.    
# n=int(input("enter the number:"))
# m=10
# for i in range(1,m+1):
#     print(f" {n} X {i} is {n*i}")
# print()

# positive_number_count=0
# negative_number_count=0
# number_is_negative=False
# while number_is_negative is not True:
#     number=int(input("enter the number:"))
#     if number>0:
#         positive_number_count+=1
#     elif number<0:
#         negative_number_count+=1 
#     elif number==-1:
#         number_is_negative=False 
# print(positive_number_count)          
# print(negative_number_count)




# empty_list=[]
# for i in range(1,10):
#     variable=i**3
#     empty_list.append(variable)
# print(sum(empty_list))

# def bill_amount(name,quantity_of_product,value,discount,tax_rate=.18):
#     total_value_of_product=quantity_of_product*value
#     print(f"{total_value_of_product}")

#     discount_on_product= total_value_of_product*(discount/100)
#     print(f"{discount_on_product}")

#     discounted_price=total_value_of_product-discount_on_product

#     tax=discounted_price(tax_rate/100)

#     print(f"{tax}")


# name=input("enter the name of the product")
# quantity_of_product=int(input("enter the quantity of the product"))
# value=int(input("enter the price of the product"))
# bill_amount(name,quantity_of_product,value,discount=.10)

for i in range(0,5):
    for j in range(i):
        print("8",end=" ")

    print()    