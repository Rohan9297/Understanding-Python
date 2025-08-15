import numpy as np

arr=np.array([[45,56 , 3,4,6,9],[ 5 ,45 , 2,45,67,45], [ 4 ,56, 92,5 ,45 , 2],])

print(arr)
# slicing is used ":" to differntiate
# print(arr[:])
print("the all elment from the row ")
print()
# accsesing the only element from the array 
print(arr[0:2,2:3])
print()
print(arr[1:3:,2:5:2])
