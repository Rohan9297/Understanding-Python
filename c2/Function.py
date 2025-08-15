#1.Positional arguement
def my_function(x,y=20):
     print(x,y)#o/p -> 10 20
my_function(10,20)
#2.Keyword Arguement
my_function(y=20,x=10)#o/p -> 10 20

#3.Default Arguement
my_function(10)  #o/p -> 10 20
my_function(10,30) #o/p -> 10 30

#Variable length Arguement
def my_var(*arg):
    for a in arg:
        print(a)
my_var("Hello","from","Geeksforgeeks","Hi")
