# # # there are some 
import random

# a=random.random()
# print(a)
# b=random.uniform(1,9)

# print(b)

# l=[1,3,4,55,64,32,56,67]
# ran=random.choice(l)
# print(ran)
# random.shuffle(l)
# print(l)



# # write a programe on random topic 
# # here two coin toss it gives the random output
# lt=[1,0]
# a=random.choice(lt)
# print(a)
# if a==1:
#     print("head")
# else:
#     print("tail")

    # example 2:

names="rohan prathmesh devraj pruthivraj"
names_split=names.split(" ")
names_split=random.randint(0,3)
if names_split==0:
    print("bill will be pay rohan")
elif names_split==1:
    print("bill will be pay prathmesh")
elif names_split==2:
    print("bill will be pay devraj")
# else:
#     print("bill will be pay pruthviraj")


name=input("enter the list of the separate by commas")
name_list=name.split(",")
lenght=len(name_list)
random_choice=random.randint(0,lenght-1)
print(f"{name_list[random_choice]} will pay the bill" )
