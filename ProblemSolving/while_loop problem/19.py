# write the programe that takes a full name and display only first name

def do(name):
    first_name=name.split()
    print(first_name[0])

full_name=input("enter the full name")
do(full_name)    