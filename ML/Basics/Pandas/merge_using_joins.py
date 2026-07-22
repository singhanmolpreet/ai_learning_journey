import pandas as pd
stores = pd.DataFrame({                 # WHAT: "Dimension table" — store metadata.
    'Store':    ['A', 'B', 'C', 'D'],  # WHY: Store D exists here but not in sales — tests outer join behavior.
    'City':     ['Delhi', 'Mumbai', 'Pune', 'Chennai'],
    'Manager':  ['Raj', 'Priya', 'Amit', 'Sara']
})

sales = pd.DataFrame({                  # WHAT: "Fact table" — transactional data.
    'Store':  ['A', 'B', 'C', 'E'],    # WHY: Store E exists here but not in stores — tests left join behavior.
    'Sales':  [200, 450, 300, 100]
})

# --- Inner join (default) ---
inner = pd.merge(sales, stores, on='Store', how='inner')
                                        # WHAT: Keeps only rows where Store exists in BOTH DataFrames.
                                        # WHY: Default behavior — safe when you're sure both sides match.
                                        # IMPACT: Store D (metadata only) and Store E (sales only) both disappear.
print("Inner:\n", inner)

# --- Left join ---
left = pd.merge(sales, stores, on='Store', how='left')
                                        # WHAT: Keeps ALL rows from the left (sales), adds metadata where available.
                                        # WHY: Use when your left table is the "source of truth."
                                        # IMPACT: Store E appears with NaN for City and Manager.
print("\nLeft:\n", left)

# --- Outer join ---
outer = pd.merge(sales, stores, on='Store', how='outer')
                                        # WHAT: Keeps ALL rows from BOTH tables; NaN where no match.
                                        # WHY: Use for auditing — see what's missing on either side.
                                        # IMPACT: Store D gets NaN for Sales; Store E gets NaN for City/Manager.
print("\nOuter:\n", outer)

# --- Right join ---
right = pd.merge(sales, stores, on='Store', how='right')
                                        # WHAT: Keeps ALL rows from RIGHT table (stores).
                                        # WHY: Use when store info is primary and must be preserved.
                                        # IMPACT: Missing matches in sales → NaN (e.g., Store D sales missing).
print("\nRight:\n", right)

# --- Outer join ---
outer = pd.merge(sales, stores, on='Store', how='outer')
                                        # WHAT: Keeps ALL rows from BOTH tables; fills NaN where no match.
                                        # WHY: Use for full data visibility and auditing mismatches.
                                        # IMPACT: Unmatched rows from either side appear with NaN values.
print("\nOuter:\n", outer)


