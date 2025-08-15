# input1=int(input("enter the no of rows :"))
# for i in range(input1):
#     for j in range(i+1):
#         print("*",end=' ')
#     print()
# output:-
# *
# * *
# * * *
# * * * *
       
# n=5
# for i in range(n):
#     for j in range(i,n):
#         print(" ",end='')
#     for j in range(i+1):
#         print("*",end=' ')
#     print()        
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=' ')
#     print()
          
# output:-
#           * 
#         * *
#       * * *
#     * * * *
#   * * * * *
# row=int(input("enter no of rows:"))
# for i in range(row):
#     for j in range(i+1):
#         print(" ",end='')
#     for  j in range(i,row):
#         print("*",end='')
#     print()

    #for an draw the traingle of the diamond structure :
# n=5
# for i in range(n-1):
#     for j in range(i,n):
#         print(" ",end=' ')
#     for j in range(i):
#         print("*",end=' ')
#     for j in range(i+1):
#         print("*",end=' ')
#     print()    
# for i in range(n):
#     for j in range(i+1):
#         print(" ",end=' ')         
#     for j in range(i,n-1):
#         print("*",end=' ')
#     for j in range(i,n):     
#         print("*",end=' ')
#     print()


#***** draw astructure of double hill
num=5
for i in range(num):
    for j in range(i,num):
        print(" ",end=' ')
    for j in range(i-1):
        print("*",end=' ') 
    for j in range(i):
        print("*",end=' ')
    # for j in range(i,num-1):
    #     print(" ",end=' ')
    # for j in range(i,num-1):
    #     print(" ",end=' ')
    # for j in range(i-1):
    #     print("*",end=' ') 
    # for j in range(i):
    #     print("*",end=' ')     
    print()    


#butterfly shape pattern
# n=7
# for i in range(n):
#     for j in range(i,n):
#         print("*",end=' ')
#     for j in range(i+1):
#         print(" ",end=' ')
#     for j in range(i):
#         print(" ",end=' ')    
#     for j in range(i,n):
#         print("*",end=' ')
#     print()
# for i in range(n+1):           
#     for j in range(i+1):
#         print("*",end=' ')
#     for j in range(i,n) :
#          print(" ",end=' ')
#     for j in range(i,n-1):      
#          print(" ",end=' ') 
#     for j in range(i+1):
#         print("*",end=' ')
#     print()


