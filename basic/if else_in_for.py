#tuple1=(77,44,3,7,0,7,6)
# for i in tuple1:
#    # print(i)
#     if i%6==0:
#         print(f"number is {i} divisible by six")
#         break

    
#     else:
#         print("ther is no number divisible by 6:")
# else:
#     print("loop is sucssefully completed")
#     print("exite")

user_input=input("enter the height separated by space:")
user_input_list=user_input.split()
#print(user_input_list)
count=0
for height in user_input_list:
 count=count+1
print("count of input number is :",count)

for i in range(count) :
 user_input_list[i]= int(user_input_list[i])   # type: ignore


total=0
for a in user_input_list:
 total += a  #type:ignore
print('total of the input is:',total)
avg = (total)/count
print(round(f" aveage of the numbers:{avg}"))
