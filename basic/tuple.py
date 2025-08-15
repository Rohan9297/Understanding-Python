# tuple :- it may have int also a string ,bolean,float, 
#also a mix a tuple is possible 
#******** tuple is immutable(unchangable ) but in list is muttable (changable)
tuple1=(10,43,'rohan')
print(tuple1[1])# index is used to indemtify the element in the tuple 
print(tuple1[-3])
print(tuple1[0])
tupl2=("prathmesh","rohan","sachin","10.124",(45,56,78,44))
tup3=((tuple1)+(tupl2))
print(tup3)
print(type(tuple1))#it shows the error when the mix tuple is used to find out her type 
print(tup3.count(44))
print(tup3.index('10.124'))
number=[34,54,65,87,[54,56,98,45,34],0,23,64]
print(tuple(number))#here it convert in tuple from list

string="Warana university"
# w=string.count("W")
# a=string.count("a")
# r=string.count("r")
# n=string.count("n")
# u=string.count("u")
# print(f"occurance of w is : {w}" )
# print(f"occurance of w is : {a}" )
# print(f"occurance of w is : {r}" )
# print(f"occurance of w is : {n}" )
# print(f"occurance of w is : {u}" )

count_variable=["w","a","r","n","u","s"]
for i in count_variable:
   count=string.count(i)
   print(f"occurance of {i} in string is {count}")
       

mytuple=("rohan","islampur",58,"prathmesh",)
tup2=("only_one")
print(type(tup2)) #here it shows the string data type if we not add comma the last of the string

i1,i2,*i3=mytuple
print(i1)
print(i2)
print(i3)

import sys
mytuple_1=("rohan","islampur",58,"prathmesh",)
list_1=["rohan","islampur",58,"prathmesh",]
print(sys.getsizeof(mytuple_1),"bytes")
print(sys.getsizeof(list_1),"bytes")

# tuple is more efficient than list