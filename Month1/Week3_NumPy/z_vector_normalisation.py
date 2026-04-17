# Implement a Z-Score Normalization function using ONLY NumPy.
# Z-score scaling centers data around 0 with a standard deviation of 1. 
# The formula is: z= (x-mean)/std 
# Requirements:Create a 2D NumPy array with shape (4, 3) containing any random integers.
# Calculate the mean and standard deviation for each column (axis=0).
# Apply the formula to the entire array.
import numpy as np

arr=np.random.randint(0,100, size=(4,3))

mean=np.mean(arr, axis=0)
std=np.std(arr, axis=0)

print(arr)
print(mean.shape)
z_vector_normal = (arr-mean)/std

print(z_vector_normal)
