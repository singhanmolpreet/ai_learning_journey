# The copy owns the data and any changes made to the copy will not affect original array, or vice versa

# The view does not own the data and any changes made to the view will affect the original array, or vice-versa

import numpy as np

arr = np.array([1, 2, 3, 4, 5])
x = arr.copy()
y=arr.view()
arr[0] = 42

print(f"Arr: {arr}")
print(f"Copy: {x}")
print(f"View: {y}")


