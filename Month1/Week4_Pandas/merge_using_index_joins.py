import pandas as pd

stores = pd.DataFrame({
    'Store':   ['A', 'B', 'C', 'D'],
    'City':    ['Delhi', 'Mumbai', 'Pune', 'Chennai'],
    'Manager': ['Raj', 'Priya', 'Amit', 'Sara']
}).set_index('Store')   # ✅ IMPORTANT: meaningful index

sales = pd.DataFrame({
    'Store': ['A', 'B', 'C', 'E'],
    'Sales': [200, 450, 300, 100]
 }).set_index('Store')
# --- Merge using index (both sides) ---
merge_index = pd.merge(sales, stores, left_index=True, right_index=True, how='outer')
                                        # WHAT: Merges using index of BOTH DataFrames.
                                        # WHY: Use when both tables are already indexed properly.
                                        # IMPACT: Rows align based on index values instead of columns.
print("\nMerge (Index-Index):\n", merge_index)


# --- Merge using left index + right column ---
merge_left_index = pd.merge(sales, stores, left_index=True, right_on='Store')
                                        # WHAT: Uses LEFT index and RIGHT column for matching.
                                        # WHY: When left DF index corresponds to a column in right DF.
                                        # IMPACT: Matches index values of sales with 'Store' column in stores.
print("\nMerge (Left Index):\n", merge_left_index)


# --- Merge using left column + right index ---
merge_right_index = pd.merge(sales, stores, left_on='Store', right_index=True)
                                        # WHAT: Uses LEFT column and RIGHT index for matching.
                                        # WHY: Common when right DF is already indexed.
                                        # IMPACT: Matches 'Store' in sales with index of stores.
print("\nMerge (Right Index):\n", merge_right_index)