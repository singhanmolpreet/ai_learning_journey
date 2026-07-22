import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style='whitegrid')

df = pd.DataFrame({
    'Salary': np.random.normal(85000, 15000, 90),

    'PerfScore': np.random.normal(82, 7, 90)
})
                                        # WHAT: Creates dataset with numeric variables.
                                        # WHY: Correlation requires numeric columns only.
                                        # IMPACT: Object/string columns cause correlation errors.

corr = df.corr()
                                        # WHAT: Computes Pearson correlation matrix.
                                        # WHY:
                                        #   - Measures linear relationship between variables.
                                        #   - Output range is [-1, 1]
                                        # IMPACT:
                                        #   +1 = strong positive relation
                                        #   -1 = strong negative relation
                                        #    0 = no linear relation

plt.figure(figsize=(6, 5))

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm',
    center=0,
    fmt='.2f'
)
                                        # WHAT: Draws colored heatmap of correlations.
                                        # WHY:
                                        #   - annot=True prints correlation values
                                        #   - cmap controls color palette
                                        #   - center=0 keeps neutral color at zero correlation
                                        # IMPACT:
                                        #   - Without annot, exact values are hidden
                                        #   - Without center=0, weak correlations may appear strong
                                        #   - fmt='.2f' limits decimals to 2 places

plt.title('Correlation Matrix')

plt.show()