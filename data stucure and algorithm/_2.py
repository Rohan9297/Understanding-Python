#  binary search method :
# state the problem clearly indentify the input & output format

# problem :- given rotated soretd list that was rotated some unknown number of times ,
#  we need to find the minimum number of times it was rotated  

# inputs:
        #  1. nums : sorted rotated list e.g [3,5,6,7,9]

#  ouput : 
        #   [7,9,3,5,6]
#         rotation: the number of times the sorted list was rotated e.g `2 `


# ### step 2:-
            #  come up with some input and output .
def count_rotation(nums):
    position=1

    while position < len(nums):

        if position>0 and nums[position]<nums[position-1]:
            pass

      
#### step 3: 
test0 = {
    'input':{
        'nums':[19,25,29,3,5,6,7,9,11,14]
    },
    'output':3
}
test1 = {
    'input':{
        'nums':[7,9,19,25,29,3,5,6]
    },
    'output':5
}
test2 = {
    'input':{
        'nums':[3,5,6,7,9,11,14,19,25,29]
    },
    'output':0
}
test3 = {
    'input':{
        'nums':[29,3,5,6,7,9,11,14,19,25]
    },
    'output':1
}
# test4 = {
#     'input':{
#         'nums':[19,25,29,3,5,6,7,9,11,14]
#     },
#     'output':3
# }
tests=[test0,test1,test2,test3]

# num0=test['input']['nums']
# output0=test['output']
print(tests)
result0=count_rotation('nums') 

result0,result0==output # type: ignore