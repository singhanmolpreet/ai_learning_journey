import numpy as np

sales = np.array([                      # WHAT: Original 3×3 sales matrix. Never touch this again.
    [200, 450, 300],                    # WHY: Keeping raw data immutable is a core engineering discipline.
    [150, 300, 500],                    # IMPACT: Mutating this (as you did) poisons every downstream step.
    [400, 250, 350]
])

# --- 1. Memory Audit ---
print("--- Memory ---")
print(f"dtype: {sales.dtype}  shape: {sales.shape}  nbytes: {sales.nbytes}  itemsize: {sales.itemsize}")

# --- 2. Vectorization ---
revenue = sales * 1.15                  # WHAT: Element-wise multiply — no loop.
print("\n--- Revenue (with tax) ---")   # WHY: Broadcasting scalar 1.15 across all 9 elements.
print(revenue)                          # IMPACT: Without float input, result might truncate on older NumPy.

# --- 3. Broadcasting ---
target_bonus = np.array([50, 100, 75]) # WHAT: Shape (3,) — one bonus per month column.
revenue_with_bonus = revenue + target_bonus
                                        # WHY: (3,3) + (3,) → NumPy stretches bonus across all 3 rows.
                                        # IMPACT: Adding to sales (not revenue) breaks the task requirement.
print("\n--- Revenue + Bonus ---")
print(revenue_with_bonus)

# --- 4. Axis Logic (on original sales) ---
sales_per_store = np.sum(sales, axis=1) # WHAT: Collapses columns → shape (3,). One total per store.
sales_per_month = np.sum(sales, axis=0) # WHAT: Collapses rows → shape (3,). One total per month.
print("\n--- Sales per Store (axis=1) ---")
print(sales_per_store)                  # → [ 950  950 1000]
print("\n--- Sales per Month (axis=0) ---")
print(sales_per_month)                  # → [ 750 1000 1150]

# --- 5. Normalization (on original sales) ---
min_val = np.min(sales)                 # WHAT: Global min across all elements = 150.
max_val = np.max(sales)                 # WHAT: Global max = 500.
                                        # WHY: Named min_val/max_val — never shadow built-ins min/max.
normalized = (sales - min_val) / (max_val - min_val)
print("\n--- Normalized Sales ---")
print(np.round(normalized, 2))