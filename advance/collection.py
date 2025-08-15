# collection :- counter , namedtuple , orderddict, defaultdict , deque 

# from collections import Counter
# a="aaaaaaaaaaadddddddgggggggghhhh"
# my_counter=Counter(a)
# print(my_counter)
# print(my_counter.most_common(5))
# print(my_counter.elements())

from collections import namedtuple
point=namedtuple("point",'x,y')
pt=point(1,-4)
print(point)
print(pt)
print(pt.x,pt.y)

# from collections import OrderedDict
# dict1={
     
# }