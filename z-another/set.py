# set:-write down in curly bracket
#it also take the mix value in the element  
#duplicate item not allowed in this set but it allow in tuple and list
#set are unorder hence indexing is not possible  
#set in immutable i.e it not changeble

set1={10,78,'rohan',85,85.55,1,0,True,False}
print(set1)
set1.add('prathmesh')
print(set1)
print(len(set1))
set1.remove('rohan')
print(set1)
print(set1.pop())
print(set1.discard(679)) #discard is extamble version of the remove

# union operation:
_1set={'rohan ' 'parth ' 'tanvi ' 'sneha ' 'prachi '}
_2set={56,67,55,44,33,66,77,88,11}
_set3={'gh ' 'a ' 'b ' 'c ' 'd '}
print(_1set.union(_2set))
print(_1set|_2set|_set3)
