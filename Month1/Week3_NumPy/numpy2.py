# Problem Statement: 
# 1. Slice the array to get the first 12 hours (Day shift).
# 2. Use a Boolean Mask to find all readings in the full 24h period > 120 BPM.
# 3. Count how many "Crisis" events occurred.

import numpy as np

# Dummy Data: 24 hours of readings
hr_24h = np.array([72, 75, 80, 125, 130, 70, 68, 72, 74, 140, 80, 82, 
                   75, 77, 79, 81, 115, 122, 125, 70, 65, 62, 68, 70])

# TODO: WRITE YOUR LOGIC HERE

# 1. Slice: Get the first 12 readings (index 0 to 11)
day_shift = hr_24h[0:12]

# 2. Masking: Create a boolean array where hr_24h > 120
crisis_mask = hr_24h>120

# 3. Filtering: Use that mask to extract the actual HR values that were > 120
crisis_values = hr_24h[crisis_mask]

# 4. Count: Use np.sum() on the mask or len() on the values to find the count.
crisis_count=np.sum(crisis_mask)
# HALT: Show me your slice, your crisis values, and the total count.
print(day_shift)
print(crisis_mask)
print(crisis_values)
print(crisis_count)