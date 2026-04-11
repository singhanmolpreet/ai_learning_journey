#Permutation 

#Two Functions: shuffle and permutation
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(np.random.permutation(arr))    #No changes to original array

np.random.shuffle(arr)               #Make changes to Array
print(arr)