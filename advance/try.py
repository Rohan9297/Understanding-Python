maydict2=dict(name="rohan",age=21,email="rohankolekar@66gmail.com")
print(maydict2)

value=maydict2["age"]
print(value)

maydict2["city"]="islampur"
print(maydict2)

del(maydict2["age"])
print(maydict2)

maydict2.popitem()
print(maydict2)

for key,value in maydict2.items():
    print(key,value)

mydict1={"name":"rohit","age":21 ,"email":"rohitkolekar@66gmail.com"} 
mydict1.update(maydict2)   
print(maydict2)

number=(10,47)
dic={number:57} # here in the dictionary tuple is added but we can not add list
print(dic)
