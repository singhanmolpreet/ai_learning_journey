import numpy as np

# Set seed for reproducibility
np.random.seed(42)

# 1. Generate 1,000 days of random "fluctuations" 
# (Mean=0, Std Dev=1, Size=1000)
daily_changes = np.random.normal(0, 1, 1000)

# 2. Calculate the cumulative sum to see the "walk"
# This turns [1, -1, 2] into [1, 0, 2]
cumulative_changes = np.cumsum(daily_changes)

# 3. Add the baseline heart rate (70)
vitals_series = 70 + cumulative_changes

# TODO: WRITE YOUR LOGIC HERE

# 1. Find the max and min of 'vitals_series'
print(f"Highest: {np.max(vitals_series)}")
print(f"Lowest: {np.min(vitals_series)}")
# 2. Create a mask for days where HR > 80
mask=vitals_series>80
# 3. Calculate how many days the patient was > 80
high_hr_days=np.sum(mask)
print(f"High HR Days: {high_hr_days}")