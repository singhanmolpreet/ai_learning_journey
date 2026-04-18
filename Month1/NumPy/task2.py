# Question 2: 2D Array Operations
# arr = np.array([[1, 2, 3],
#                 [4, 5, 6],
#                 [7, 8, 9]])

# 👉 Do the following:

# Extract the second column
# Find the sum of each row
# Transpose the matrix
# Multiply each element by 2

import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print(f"Array: {arr}")

print(f"\nSecond Column: {arr[:,1]}")

sum=np.sum(arr, axis=1)
print(f"\nSum of rows: {sum}")

transposed=np.transpose(arr)
print(f"\nTranspose: {transposed}")

arr=arr*2
print(f"\nArr*2: {arr}")