# Write a program to accept three numbers and print them in ascending and descending order.
def order(*number):
    empty_list=[]
    max_number=0
    for num in number:
        if num > max_number:
            max_number=num
            empty_list.append(num)
    print(empty_list)

list1=[23,45,67,43,56] 
print(order(list1)) 
  