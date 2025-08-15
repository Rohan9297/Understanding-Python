import numpy as np
from numpy.random import Generator as gen
from numpy.random import PCG64 as pcg # pcg stand for permuted congruential generator (pcg) before this we use lcg (linear) it is qsudo number generator
arr_rg=gen(pcg())
normal_array=arr_rg.normal(size=(3,3))
print(normal_array)


integer_array=arr_rg.integers(low=0, high=10, size=(5,5))
print(integer_array)