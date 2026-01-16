import numpy as np

array=np.array([1,2,3,3,2,2,3,2,2,3,7])
arr=np.where(array==3)
print(arr)

arr_add=np.array([2])
arr_div=np.array([3])
arr_mul=np.array([5])
arr_sub=np.array([6])

arr_add = arr_add + 5

# Subtract a scalar
arr_sub = arr_sub - 5

# Multiply
arr_mul = arr_mul * 2

# Divide
arr_div = arr_div / 2

print(arr_div)
print(arr_add)
print(arr_mul)
print(arr_sub)