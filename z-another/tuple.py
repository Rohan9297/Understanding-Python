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