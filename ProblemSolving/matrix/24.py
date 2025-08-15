#  Write a program that reads a 3x3 matrix and calculates the
#  average of the values present in the even positions (sum of the
#  even indices) of the matrix.
import random
matrix=[]

print("enter the matrix element of 3 X 3 matrix ")

for _ in range(3):
    row=[]
    for _ in range(3):
        value=random.randint(0,10)
        row.append(value)
    matrix.append(row)    

for row in matrix:
 print(matrix)
sum_of_even=0
count_even=0

for i in range(3):
   for j in range(3):
      if (i+j)%2==0:
         sum_of_even+=matrix[i][j]
         count_even+=1

print(f"sum is the :{sum_of_even} \ntotal count is:{count_even}")
avg=sum_of_even/count_even

print(avg)