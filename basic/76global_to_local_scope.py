# local scope:-it access by only perticular block of code i.e in the function
# global scope:-it access from anyware hence it is knows as global 

 ###*******we can modify direcly the global variable but we can modify using the {global} keyword ******
a=5
b=6
def add():
  sum=0 # local
  sum=a+b
  print(sum)
# blog scope:-is not valid in the function is valid in the loop and conditional statement

a=100
def dispaly():
    a=10
    print(a)
    def show():
        print(a)
    show()    
dispaly()    

name="rohan' python "
def display():
   global name
   name=name+" coding"
   print(name)
print(name)   
display()
print(name)
