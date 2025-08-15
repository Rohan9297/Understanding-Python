import numpy as np
# cpnvert the one dimentional array to n dimentional array

arr = np.array([45,56,3,5,67,2,4,56,92])
print(arr)

reshaped=arr.reshape(3,3)
print(reshaped)

flattened = reshaped.flatten()
flattened[3]=67
print(flattened)

raveled=reshaped.ravel()
raveled[4]=45
print(raveled)

print(reshaped)



# fetching the value