import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])

newarr = np.array_split(arr, 3)         #np.array_split(array, number of parts)

print(newarr)

newarr1 = np.array_split(arr, 5)

print(newarr1)