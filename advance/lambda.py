factorial=lambda n: n*(n-1)
print(factorial(5))

def sort(x):
    return x[1] 

list2d=[(1,2),(23,3),(-4,45),(4,4)]
sorted_list=sorted(list2d,key=lambda x:x[0]+x[1])
print(list2d)
print(sorted_list)