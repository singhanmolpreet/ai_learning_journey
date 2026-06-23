import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns                   # WHAT: Imports Seaborn statistical visualization library.
                                        # WHY: Seaborn natively understands DataFrames and adds stat layers.
                                        # IMPACT: Without this, every statistical overlay requires manual computation.

sns.set_theme(style='whitegrid')        # WHAT: Sets global plot theme — whitegrid adds horizontal reference lines.
                                        # WHY: Professional default; much better than Matplotlib's grey background.
                                        # IMPACT: Remove and plots revert to default Matplotlib styling.

df = pd.DataFrame({
    'Dept':      ['Eng']*30 + ['HR']*30 + ['Sales']*30,
    'Salary':    np.concatenate([
                     np.random.normal(95000, 15000, 30),
                     np.random.normal(70000, 10000, 30),
                     np.random.normal(80000, 12000, 30)
                 ]),
    'PerfScore': np.concatenate([
                     np.random.normal(85, 8, 30),
                     np.random.normal(78, 6, 30),
                     np.random.normal(82, 7, 30)
                 ])
})

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Boxplot
sns.boxplot(data=df, x='Dept', y='Salary', hue='Dept', palette='Set2', ax=axes[0])
                                        # WHAT: Shows median, IQR, whiskers, and outliers per department.
                                        # WHY: Reveals salary spread and outliers simultaneously — histogram can't.
                                        # IMPACT: Replace with violinplot for full distribution shape.
axes[0].set_title('Salary by Department')

# Violin plot
sns.violinplot(data=df, x='Dept', y='PerfScore', hue='Dept', ax=axes[1], palette='Set2')
                                        # WHAT: Combines boxplot with kernel density — shows distribution shape.
                                        # WHY: Bimodal distributions (two humps) are invisible in boxplots.
                                        # IMPACT: Narrow violin = concentrated scores; wide = high variance.
axes[1].set_title('PerfScore Distribution')

# Heatmap (correlation matrix)
numeric_df = df[['Salary', 'PerfScore']]
corr = numeric_df.corr()               # WHAT: Computes pairwise Pearson correlation — values in [-1, 1].
                                        # WHY: Reveals linear relationships between all numeric feature pairs.
                                        # IMPACT: corr() only works on numeric columns — object columns cause error.
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0,
            fmt='.2f', ax=axes[2])     # WHAT: Draws colored grid with correlation values annotated.
                                        # WHY: center=0 makes the colormap neutral at zero correlation.
                                        # IMPACT: Without center=0, weak correlations look strong due to scale shift.
axes[2].set_title('Correlation Matrix')

plt.tight_layout()
plt.show()