# Question 1: Array Manipulation

# You are given a NumPy array:

import numpy as np
arr = np.array([10, 20, 30, 40, 50])

# 👉 Perform the following operations:

# Replace all values greater than 25 with 0
# Reverse the array
# Find the mean and standard deviation

arr[arr>25]=0
reversed=np.flip(arr)

mean=np.mean(arr)
std=np.std(arr)

print(arr)
print(reversed)
print(mean)
print(std)