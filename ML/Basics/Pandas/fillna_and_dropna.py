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

# --- Dropping ---
df_dropped = df.dropna()                # WHAT: Removes any row containing at least one NaN.
                                        # WHY: Safe only when missing rows are random and few (<5%).
                                        # IMPACT: With our data, drops 3 of 5 rows — catastrophic data loss.

df_dropped_col = df.dropna(subset=['Sales'])
                                        # WHAT: Only drops rows where Sales specifically is NaN.
                                        # WHY: More surgical — Region NaN is tolerable, Sales NaN is not.
                                        # IMPACT: Preserves rows where only non-critical columns are missing.

# --- Filling ---
df['Sales'] = df['Sales'].fillna(df['Sales'].median())
                                        # WHAT: Replaces NaN in Sales with the column median.
                                        # WHY: Median is robust to outliers; mean is pulled by extreme values.
                                        # IMPACT: Using mean on skewed sales data over-inflates imputed values.

df['Region'] = df['Region'].fillna(df['Region'].mode()[0])
                                        # WHAT: Replaces NaN in Region with the most frequent value.
                                        # WHY: For categorical columns, mode is the correct imputation strategy.
                                        # IMPACT: mode() returns a Series — [0] extracts the top value.

print("\nCleaned:\n", df)