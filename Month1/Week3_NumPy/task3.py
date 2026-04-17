# ⚡ Question 3: Logical & Indexing Challenge
# arr = np.array([5, 12, 7, 18, 3, 21])

# 👉 Solve:

# Find all elements greater than 10
# Get indices of elements less than 10
# Replace even numbers with -1
# Count how many numbers are divisible by 3
import numpy as np
arr = np.array([5, 12, 7, 18, 3, 21])

print(f"Element greater than 10: {arr[arr>10]}")

indexes=np.where(arr>10)[0]
print(f"Indexes: {indexes}")

new_arr=np.copy(arr)
new_arr[new_arr%2==0]=-1
print(f"Replace even number with -1: {new_arr}")

multiple3 = np.count_nonzero(arr % 3 == 0)
print(f"Divisble by 3: {multiple3}")

