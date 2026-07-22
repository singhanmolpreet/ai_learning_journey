import pandas as pd

# -----------------------------------------
# 1. Create original DataFrame
# -----------------------------------------
df = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D', 'E'],
    'Salary': [50000, 90000, 75000, 120000, 85000]
})

print("Original DataFrame:")
print(df)
print("\nIndex labels:", df.index.tolist())  # [0, 1, 2, 3, 4]


# -----------------------------------------
# 2. Filter rows where Salary > 80000
# -----------------------------------------
df_filtered = df[df['Salary'] > 80000]

print("\nFiltered DataFrame (Salary > 80000):")
print(df_filtered)

# ⚠️ Important: Index is NOT reset
print("\nIndex labels after filtering:", df_filtered.index.tolist())
# Output will be [1, 3, 4]


# -----------------------------------------
# 3. Difference between iloc and loc
# -----------------------------------------

# iloc → works on POSITION (0-based order)
print("\nUsing iloc (position-based):")
print("df_filtered.iloc[0]:")
print(df_filtered.iloc[0])  # First row by position → B

# loc → works on LABEL (index value)
print("\nUsing loc (label-based):")
try:
    print("df_filtered.loc[0]:")
    print(df_filtered.loc[0])  # ❌ Error (label 0 doesn't exist)
except KeyError as e:
    print("KeyError:", e)


# -----------------------------------------
# 4. Reset index to fix mismatch
# -----------------------------------------
df_reset = df_filtered.reset_index(drop=True)

print("\nAfter reset_index(drop=True):")
print(df_reset)

# Now index is clean
print("\nNew index labels:", df_reset.index.tolist())  # [0, 1, 2]


# -----------------------------------------
# 5. Now loc and iloc both behave nicely
# -----------------------------------------
print("\nNow both loc and iloc work consistently:")

print("\ndf_reset.iloc[0]:")
print(df_reset.iloc[0])  # First row

print("\ndf_reset.loc[0]:")
print(df_reset.loc[0])   # Same row (label = position now)


# -----------------------------------------
# 6. What happens WITHOUT drop=True
# -----------------------------------------
df_with_old_index = df_filtered.reset_index()

print("\nReset index WITHOUT drop=True:")
print(df_with_old_index)

# Old index becomes a new column named 'index'
print("\nColumns after reset:", df_with_old_index.columns.tolist())