# total=0
# number=int(input("enter the number"))
# while number>=0:
#     total+=number
#     number=int(input("enter the number:"))
# print(f"total sum is:{total}")



#break:-means immediately exist form the loop
# count=0
# while count<=10:
#     count+=1
#     if count==7:
#         break
#     print("hello form the rohan")

#     print(count)
# print("out from the loop")    

#break statement in nested loop:
# list1=["hi","hello","welcome"]
# pandav=["ushishtar",'arjun','bhim','nakul and sahdev']
# for item in list1:
#     for item2 in pandav:
#         print(item,item2)
#         if item=='hello' and item2=='arjun':
#             break                               # here the break statement is in nsted loop so it immediately exist from the nearest loop 
#         #and does not execute the further condition 
#     print("out from inner loop:")    
# print("out from this loop:")        
#continue :- whatever the statement written just after  the "continue" within the block of code those will be skiped and iterate next condition exuted

add=0
while add in range(0,100):
    add+=1

    if  add%add==0:
        print(add)
    else:
        continue
print("exist from the while loop")        

