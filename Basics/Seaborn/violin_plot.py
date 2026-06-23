# Violin Plot — Performance Score Distribution
# Purpose

# A Violin Plot visualizes:

# Distribution shape
# Density of values
# Median and spread
# Multiple peaks (bimodal distributions)

# It combines:

# Boxplot
# Kernel Density Estimation (KDE)

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style='whitegrid')       # WHAT: Applies Seaborn theme with background grid.
                                        # WHY: Helps compare score levels visually.
                                        # IMPACT: Plot looks less professional without theme.

df = pd.DataFrame({
    'Dept': ['Eng']*30 + ['HR']*30 + ['Sales']*30,

    'PerfScore': np.concatenate([
        np.random.normal(85, 8, 30),
        np.random.normal(78, 6, 30),
        np.random.normal(82, 7, 30)
    ])
})
                                        # WHAT: Creates dataset containing performance scores.
                                        # WHY: Violin plot requires numeric distribution data.
                                        # IMPACT: More data gives smoother density estimation.

plt.figure(figsize=(7, 5))

sns.violinplot(
    data=df,
    x='Dept',
    y='PerfScore',
    palette='Set2'
)
                                        # WHAT: Creates violin plot of performance scores.
                                        # WHY:
                                        #   - Width shows data density
                                        #   - Thick region = many employees
                                        #   - Thin region = fewer employees
                                        # IMPACT:
                                        #   - Detects multimodal distributions
                                        #   - Better than boxplot for shape analysis
                                        #   - Wider violin = more variability

plt.title('Performance Score Distribution')

plt.show()