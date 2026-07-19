import pandas as pd
df = pd.DataFrame({
    'Store':   ['A','B','C','A','B','C','A','B','C'],
    'Month':   ['Jan','Jan','Jan','Feb','Feb','Feb','Mar','Mar','Mar'],
    'Sales':   [200, 450, 300, 150, 300, 500, 400, 250, 350],
    'Returns': [10,   20,  15,   5,  25,  30,  20,  10,  18]
})

# --- Basic GroupBy ---
store_avg = df.groupby('Store')['Sales'].mean()
                                        # WHAT: Groups rows by Store, extracts Sales column, computes mean.
                                        # WHY: groupby returns a GroupBy object (lazy); .mean() triggers execution.
                                        # IMPACT: Without ['Sales'], mean() runs on all numeric cols — Returns too.

print("Average Sales per Store:\n", store_avg)

# --- Multiple aggregations ---
summary = df.groupby('Store').agg(      # WHAT: agg() applies different functions to different columns.
    total_sales   = ('Sales', 'sum'),   # WHY: Named aggregation syntax (Pandas 0.25+) gives clean column names.
    avg_sales     = ('Sales', 'mean'),  # IMPACT: Old .agg({'Sales': ['sum','mean']}) creates MultiIndex columns
    total_returns = ('Returns', 'sum'), #         — much harder to work with downstream.
    months_active = ('Month', 'count')
)
print("\nStore Summary:\n", summary)

# --- GroupBy + Transform (keeps original shape) ---
df['store_mean'] = df.groupby('Store')['Sales'].transform('mean')
                                        # WHAT: Computes group mean but broadcasts it back to each original row.
                                        # WHY: Unlike .mean() which collapses rows, transform() preserves shape.
                                        # IMPACT: Critical for feature engineering — adds "group average" as a feature.

print("\nWith store mean column:\n", df)
