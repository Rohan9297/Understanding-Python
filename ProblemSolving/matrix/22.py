# # write the program to demonstrate the matrix
# print("the user defined matrix as follows:")
# matrix=[[0,0,0],
#         [0,0,0],
#         [0,0,0]]
# for i in range(3):
#     for j in range(3):
#         value=int(input(f"({i},{j}):"))
#         matrix[i][j]=value
# print("matrix:")        
# for row in matrix:
#     print(row)

# assiginig second matrix:    # 
import random
new_matrix=[]
for i in range(4):
    row=[]
    for j in range(4):
      value=random.randint(0,100)
      row.append(value)  
    new_matrix.append(row)
print("matrix:")   
for row in new_matrix:
    print(row)