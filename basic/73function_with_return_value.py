# ***** there are two types of return 1 is implicit and other is explicit*******
# we can not use the return function outside the function 
def fun_name(a,b):
    c=a+b
    # print(c)
    return c 
    # return a+b
    # return    
print(fun_name(10,20) )


def capital(Name,Name2):
    # first_letter=" "
    # for char in Name(0,1):
    #   first_letter=char
    # print(first_letter)
     formated=Name.title()
     format2=Name2.title()
     return f"{formated} {format2}"

variable=(capital("rohan","kolekar"))
print(variable)

