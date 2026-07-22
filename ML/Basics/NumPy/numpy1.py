# Problem Statement: 
# 1. Create a NumPy array of 10 random heart rate readings between 60 and 100.
# 2. Add 5 BPM to all readings (vectorized) to simulate a stress response.
# 3. Use NumPy to find the max, min, and mean of the array.

import numpy as np

# TODO: WRITE YOUR LOGIC HERE
# 1. Generate 10 random integers using np.random.randint(low, high, size of array)
vitals = np.random.randint(60,100,10)

# 2. Add 5 to every element in the array (No loops allowed!)
vitals_stressed = vitals+5

# 3. Print the stats using np.max(), np.min(), and np.mean()
print(f"Vitals: {vitals}")
print(f"Vitals Stressed: {vitals_stressed}")
print(f"Max: {np.max(vitals_stressed)}")
print(f"Min: {np.min(vitals_stressed)}")
print(f"Mean: {np.mean(vitals_stressed)}")
