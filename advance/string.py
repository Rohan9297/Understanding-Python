string="hello world"
print(string)

print(string[::-1])

if "k" in string:
    print("yes")
else:
    print("no")

new="    hello "
new=new.strip() #remove the white space
print(new)
print(string.upper())
print(string.lower())
print(new.startswith(" "))


from timeit import default_timer as timer
list1=["rohan"]*1000000
start=timer()
string1=" "
# bad
for i in list1:
    string+=i    
stop=(timer())
print(start-stop)
# good
start=timer()

string=" ".join(list1)
stop=timer()
print(start-stop)

