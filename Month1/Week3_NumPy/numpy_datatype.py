# i - integer
# b - boolean
# u - unsigned integer  (0 and Positive) 
# f - float
# c - complex float
# m - timedelta
# M - datetime
# O - object
# S - string
# U - unicode string
# V - fixed chunk of memory for other type ( void )

import numpy as np

arr = np.array([1, 2, 3])
print(arr.dtype) # Output: int64 (or int32 depending on OS)

#2. Specifying a Type
small_arr = np.array([1, 2, 3], dtype='uint8')
print(small_arr)

#3. Converting Types (astype)
float_arr = np.array([1.1, 2.8, 3.5])
int_arr = float_arr.astype('int32') # Results in [1, 2, 3]
print(int_arr)

#Datetime and Timedelta
date = np.array(['2023-01-01'], dtype='M')
later = np.array(['2023-01-05'], dtype='M')

duration = later - date
print(duration)
print(duration.dtype) # Output: timedelta64[D]