import numpy as np

from numpy import random

# x=random.randint(100) it generate the integer
# print(x)

# x=random.rand() it generate the floating number betweenn 0 and 1
# print(x)

# generate the array using the random nuber
array=random.randint((200),size=(3,3))
print(array)

# random permutation:-
from numpy import random

# Generate a 2x3 array of random numbers from a normal distribution
# loc=1 means the mean of the distribution is 1
# scale=2 means the standard deviation of the distribution is 2
x = random.normal(loc=1, scale=2, size=(2, 3))

print(x)