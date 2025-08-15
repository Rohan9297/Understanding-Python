# find out the maximum number from three number

# def maximun_of_two(n1,n2):
#     if n1>n2:
#         return n1
#     return n2
      
# def maximum_of_three(n3,n1,n2):
#         return maximun_of_two(n3, maximun_of_two(n1,n2))

# print(maximum_of_three(10,20,30,))

#quation 2:
# Write a Python function to sum all the numbers in a list.
# Sample List : (8, 2, 3, 0, 7)
# Expected Output : 20

# def sum(add):
#      addition=0
#      for i in range(0,len(list1)):
#           addition+=list1[i]
#      print(addition) 
# list1=[8, 2, 3, 0, 7]     
# sum(list1)
#  or we can alos solve this problem bt using the folowing way:
# def addition(*number):
#      total=0
#      for i in number:
#           total+=i
#      return total
# print(addition(8, 2, 3, 0, 7) )

#quation 3:
#   Write a Python function to multiply all the numbers in a list.
# Sample List : (8, 2, 3, -1, 7)
# Expected Output : -336
# def multiplication(numbers):
#     total=1
#     for i in range(0,len(numbers)):
#         total=numbers[i]*total
#     return total
# lsi=[8, 2, 3, -1, 7]
# result=multiplication(lsi) 
# print(result)  


# 4. Write a Python program to reverse a string.
# Sample String : "1234abcd"
# Expected Output : "dcba4321"
def reverse_string(reverse):
    new_string=" "
    for i in range(len(reverse)):
        new_string=reverse[::-1]
    return new_string
actual_string="1234abcd"
result=reverse_string(actual_string)    
print(result)

# also we can solve these problem by following way:
def rev_str(text):
    rstr=" "
    index=len(text)
    rstr+=text[index-1]
    index-=1
    return rstr
result=rev_str("1234abcd")
print(result)

