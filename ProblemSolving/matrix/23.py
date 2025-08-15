# write the programe todispaly the matrix where the matrix is filled by random number:

import random
matrix=[]
for i in range(4):
    row=[]
    for j in range(4):
        value=random.randint(0,100)
        row.append(value)
    matrix.append(row)
print("original matrix:")   
for row in matrix:
 print(row)

# transpose of matrix 
transposed_matrix=[]
for i in range(3):
    row=[]
    for j in range(3):
      transposed_matrix[i][j]=matrix[j][i]

for row in transposed_matrix:
    print(row)        
        