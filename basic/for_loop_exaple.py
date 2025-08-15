# Use a for loop to create a list of squares of numbers from 1 to 10
# list1=[]
# num=0
# for i in range(1,11):
#     num=i*i
#     list1.append(num) #here append function is used to add the number in the list becuse list is mmuttable
# print(list1)
#Write a for loop that searches for a number in a list. If the number is found, print "Found it!" and break the loop. If the loop completes without finding the number, print "Not found.
import random
user_input=input("enter the height separated by space:")
user_input_list=user_input.split()
length=len(user_input_list)
target=random.randint(0,length) 
print(target)
print(user_input_list)
count=0
for num in user_input_list:
 count=count+1

# for i in range(0,length) :
#  user_input_list[i]= int(user_input_list[i])   # type: ignore
 for f in user_input_list:
   if f==target:
     print("found it:")
     break
else:
    print(" oops! not found")
     