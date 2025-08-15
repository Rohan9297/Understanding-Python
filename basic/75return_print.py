# print is function which we return by entering the information in quatoes
# where the return is keyword and return the value to the caller 
# every function return the value so it will be inplicitly or explicitly 
# the value  of return can be used again i.e is another function :-

def fun1(a):
    return a+1
#     c=a+b
#     print(c)
# output=fun1(2,4)    
# print(output)



def fun2(a,b):
    c=a+b
    return c
output2=fun2(2,4) 
fun1(output2)  
print(output2)