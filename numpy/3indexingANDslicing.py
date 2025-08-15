import numpy as np
arr=np.array([[45,56 , 3],[ 5 ,45 , 2], [ 4 ,56, 92]])
print(arr)

# fetching the element from the array as follows :

firstRow=arr[0]  # print the row 
print(firstRow)

secondRow=arr[1]  # print the row 
print(secondRow)

# print the elments in the matrix
el1=arr[0][2]
print(el1)

el1=arr[0,2]
print(el1)

print("the last element using the negative indexing")
print(arr[-1,-1])
print(arr[-1])

print("cange the entire row values")
arr[1]=[23,45,23]
print(arr)