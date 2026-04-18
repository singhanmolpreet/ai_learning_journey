import numpy as np
import pandas as pd
df = pd.DataFrame({
    'Store':  ['A',  'B',   'C',  'A',   'B'],
    'Sales':  [200,  np.nan, 300,  np.nan, 450],
    'Region': ['North', 'South', np.nan, 'North', np.nan]
})

# --- Detection ---
print(df.isnull())                      # WHAT: Boolean DataFrame — True where value is NaN.
                                        # WHY: Visual audit of where gaps are.
                                        # IMPACT: isnull() vs isna() — identical, isna() is the newer alias.

print(df.isnull().sum())                # WHAT: Count of NaN values per column.
                                        # WHY: First thing you run on any real dataset after df.shape.
                                        # IMPACT: If Sales has 40% NaN, dropping rows loses too much data.
                                        
                                        
# Why NOT .count()
# df.isnull().count()

# .count() does NOT count True values.
# It counts non-null entries in each column.

# But after isnull():

# There are no NaNs anymore (only True/False)
# So .count() just returns total rows