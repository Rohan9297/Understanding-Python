# print the oppsite tringle:

def right_triangle(n):
    for i in range(n+1) :
        print((n-i)* " "+" *" * (i))
right_triangle(5)    

# print the diamond triagle

def diamond_triangle(n):
    for i in range(n) :
        print((n-i)* " "+" *" * (i))
    for j in range(n):
        print(" " * (j)+ " *"*(n-j))   
diamond_triangle(n=6)    