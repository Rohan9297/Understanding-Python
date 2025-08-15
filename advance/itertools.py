# itertools:- product, permutation, combination, accumulate, groupby, and infinite iterators
# from itertools import product
# a=[2,3]
# b=[3,4]
# produ=product(a,b )
# print(produ)
# print(list(produ))
# produ=product(a,b, repeat= 2 )

# from itertools import permutations
# a=[1,2,3]
# perm=permutations(a,)
# print(list(perm))


# from itertools import combinations,combinations_with_replacement
# a=[10,34,54]
# comb=combinations(a,2)
# print(list(comb))
# com_wr=combinations_with_replacement(a,2)
# print(list(com_wr))

from itertools import groupby
# def smaller_than_three(x):
#     return x<3
# a=[1,2,3,4]
# group=groupby(a,key=lambda x:x<3)
# for key,value in group:
#     print(key,list(value))

persons=[{'name':'rohan','age':25,},{'name':'prathmesh','age':25,},
         {'name':'devraj','age':21,},{'name':'suraj','age':21}]
goup=groupby(persons, key=lambda x:x["age"])
for key,value in goup:
 print(key,list(goup))