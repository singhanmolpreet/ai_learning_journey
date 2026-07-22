import pandas as pd
df2 = pd.DataFrame({
    'Name':  ['Alice', 'Bob', 'Carol', 'Dave'],
    'Score': [88, 72, 95, 61],
    'Grade': ['B', 'C', 'A', 'D']
}, index=[10, 20, 30, 40])              # WHAT: Custom integer index — NOT 0,1,2,3.
                                        # WHY: Simulates real data where index is e.g. student ID or order ID.
                                        # IMPACT: This is where iloc vs loc diverges — watch carefully.

# --- iloc: purely positional ---
print(df2.iloc[0])                      # WHAT: Row at physical position 0 → Alice (index label 10).
                                        # WHY: iloc ignores the index label entirely; counts from 0.
                                        # IMPACT: df2.iloc[10] raises IndexError — position 10 doesn't exist.

print(df2.iloc[1:3])                    # WHAT: Rows at positions 1 and 2 (stop is exclusive, like Python slices).
                                        # WHY: Standard Python slice semantics apply to iloc.
                                        # IMPACT: iloc[1:3] gives rows 1,2 — NOT 1,2,3.

print(df2.iloc[0:2, 0:2])              # WHAT: Rows 0–1, columns 0–1 (Name and Score only).
                                        # WHY: Two-axis slicing: [row_selector, col_selector].
                                        # IMPACT: Swap to iloc[0:2, 1] to get a Series instead of DataFrame.

# --- loc: label-based ---
print(df2.loc[10])                      # WHAT: Row with index label 10 → Alice.
                                        # WHY: loc uses the actual index value, not the position.
                                        # IMPACT: df2.loc[0] raises KeyError — label 0 doesn't exist here.

print(df2.loc[10:30])                   # WHAT: Rows with labels 10 through 30 — INCLUSIVE on both ends.
                                        # WHY: loc slices are INCLUSIVE unlike iloc (stop is included).
                                        # IMPACT: This is the #1 loc vs iloc gotcha in interviews.

print(df2.loc[10:30, 'Name':'Score'])   # WHAT: Label-based 2D slice: rows 10–30, columns Name through Score.
                                        # WHY: Column names are labels — loc can slice them by name.
                                        # IMPACT: iloc equivalent would be iloc[0:3, 0:2] — harder to read.

# --- Boolean masking (most common in real work) ---
high_scorers = df2.loc[df2['Score'] > 80]
                                        # WHAT: Filters rows where Score > 80.
                                        # WHY: df2['Score'] > 80 produces a boolean Series; loc uses it as a mask.
                                        # IMPACT: Using iloc here would require converting the mask to positions first.
print("\nHigh scorers:\n", high_scorers)