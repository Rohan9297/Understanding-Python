# function in python :- 
# advantage of the function is code is more reusable ,less redable and the following is the code:-

# def great():
#     print('hello from the rohan')
# great()


 # hudle race steps are :
#  def first_target():
#   def turn_right():
#    left():
#    left()
#    left()
#  left()
#  move()
#  move()
#  turn_right()
# move()
# turn_right()
# move()
# move()
# left()
# move()
# move()

#  def first_target():
#  def first_target():
#so the  code si as follows :
# def goal():
#     move()
#     while in a 
    
# *******differance bet argument and parameter is 
# argument:-is the valu of the parameter is passed during the calling time is known as the actual parameter
# parameter:- is variable name where the value of argument is stored.
    
#  print the sum of two number by using the functiondef
# def sum(num1,num2):
#     total=num1+num2
#     print(f"sum of two number is {total}")
# sum(5,6)    

#  types of argument :
# positional srgument : is sequance type argument  with  variable name which is defined at function .
def sum(num1,num2):
    total=num1+num2
    print(f"sum of two number is {total}")
sum(5,6)
# keyword argument:here associate the value of the argument to the viariabale at calling time.
def great(name,dept):
    print(f"hi {name}")
    print(f"are you from the {dept} department")
great("rohan",dept="cse")
# default argument: by default we pass the aargument

# arbetrey argument :- here user  dont know the how many agument will pass in function so the arbetry argument is used 
#   there are two types of   
def multiply(*numbres):
    c=1
    for i in numbres:
        c*=i
    print(f"multiplication of numbers is{c}")
multiply(10,3,5,4,-1)    
multiply(10,3,5,4,-1,22,5,6,2,3)    