#List- mutable,ordered
a=[0,1,2,53,45]
print(a)
print(type(a))
a[0]=100
print(a)
a.insert(1,11)
print(a)
a.append(111)
print(a)
a.extend([76,28])
print(a)
a.sort()
print(a)
a.reverse()
print(a)

#Set-mutable,unordered,can not replace
b={1,2,3,4}
print(type(b))#class-set
b={}
print(type(b))#class-dict
b=set({})
print(type(b))#class-set
c={5,6,7}
c.remove(6)

