#comparing the the two list
name=["prathmesh","rohan","sachin","10.124"]
name2=["prathmesh","rohan","sachin","10.124"]
if name==name2:
    print("eqaul")
    if name==[3] or name2==[3]:
        print("list is empty")
        if len(name)>=3:
            print(f"list is long{len(name)} to enough")
            if "parthmesh"in name and "rohan"in name2:
                print("both are present in list")
            elif "parthmesh"in name or "rohan"in name2:
                print("anay one name present in list")
            else:
                print("both are absent:")
        else:
            print("list is to short")
    else:
        print("lists not empty")
else:
    print("not found")
print (len(name [2]))
print(name[-1])
print(len(name[2:]))
name.sort()#sort the data
print(name)
name.append("india")#add the data at the end of the list 
print(name)
name.insert(2,"rohan")#add the data  at specific position in list
print(name)
name.extend(["ro","you",'add'])#add more than one elemnt in list
print(name)
name2[1]="king"#add the number in the list
print(name2)
# name.reverse(0)  # type: ignore
# print(name)

##nested list element 

number=[34,54,65,87,[54,56,98,45,34],0,23,64]
print(number[4][4])
print(len(number))
print(number[4][-4])
print(number[len(number)-2])

list2=[10,34,90,['mohan','ram','shyam'],89]
print(list2[3][-1])

# # write a programe to hid number in list
# row1=['🥶','🥶','🥶']
# row2=['🥶','🥶','🥶']
# row3=['🥶','🥶','🥶']
# matrix=[row1,row2,row3]
# print(f"{row1}\n{row2}\n{row3}")
# position=input("enter the position of the you wan't to hide your money")
# row_number=int(position[0])
# column_number=int(position[1])
# row_selected=matrix[row_number-1]
# row_selected[column_number-1]='x'
# print(f"{row1}\n{row2}\n{row3}")

mylist=list()
print(mylist)
old_list=[-5,-4,-3,47,87,54,4,0]
new_list=sorted(old_list)
print(new_list)

list1=["rohan"]*10
print(list1)

# list comprehension;-
new=[1,2,3,4,5,6,7,8]
new1=[i*i for i in new]
print(new1)