# Problem Statement: 
# Calculate the total cost per patient using Matrix Multiplication.
# 1. Define the 'med_matrix' (3x2).
# 2. Define the 'cost_per_unit' vector (2x1).
# 3. Use np.dot() or the '@' operator to find the total cost for each patient.

import numpy as np

# Units received: [Insulin, Antibiotics]
# Patient 1: 5 units Insulin, 2 units Antibiotics
# Patient 2: 0 units Insulin, 5 units Antibiotics
# Patient 3: 10 units Insulin, 1 unit Antibiotics
med_matrix = np.array([
    [5, 2],
    [0, 5],
    [10, 1]
])

# Costs: Insulin = $2.50, Antibiotics = $12.00
cost_per_unit = np.array([2.50, 12.00])


# Perform matrix multiplication: med_matrix * cost_per_unit

# Both np.dot() and @ work the same way

total_costs = np.dot(med_matrix,cost_per_unit)
total=med_matrix@cost_per_unit
# HALT: Print total_costs. 
print(total_costs)
print(total)