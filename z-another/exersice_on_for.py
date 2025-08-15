u_input=input("enter the list element :")
s_list=u_input.split(" ")
print(s_list)

for i in range(0,len(s_list)):
    s_list[i] = int(s_list[i])  # type: ignore
print(s_list)
max_num=s_list[0] #here the first number is stored in the amx variable 
for num in s_list:
    if num>max_num:
        max_num=num
print(f"the maximum number is the {max_num}")        
#also we can convert the string into int by using for loop as follows
# count=0
# for i in s_list:
#     count+=1
# print(count)