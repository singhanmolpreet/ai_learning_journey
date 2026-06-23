# Box Plot — Salary Distribution by Department
# Purpose

# A Box Plot is used to visualize:

# Median salary
# Spread of salaries (IQR)
# Outliers
# Comparison across departments

# It is best when comparing distributions between categories.

import seaborn as sns              
import matplotlib.pyplot as plt    
import pandas as pd                
import numpy as np                 

sns.set_theme(style='whitegrid')       # WHAT: Applies Seaborn theme with white background grid.
                                        # WHY: Grid improves readability of salary ranges.
                                        # IMPACT: Without grid, value comparison becomes harder.

df = pd.DataFrame({
    'Dept': ['Eng']*30 + ['HR']*30 + ['Sales']*30,

    'Salary': np.concatenate([
        np.random.normal(95000, 15000, 30),
        np.random.normal(70000, 10000, 30),
        np.random.normal(80000, 12000, 30)
    ])
})
                                        # WHAT: Creates DataFrame containing department-wise salary data.
                                        # WHY: Boxplot compares numerical distribution across categories.
                                        # IMPACT: More rows improve statistical reliability.
                                        
print(df.head(3))

plt.figure(figsize=(7, 5))             # WHAT: Creates plotting figure of width 7 and height 5.
                                        # WHY: Prevents overlapping labels and cramped visuals.
                                        # IMPACT: Smaller size reduces readability.

sns.boxplot(
    data=df,
    x='Dept',
    y='Salary',
    palette='Set2',
    hue='Dept'
)
                                        # WHAT: Draws boxplot for salary distribution by department.
                                        # WHY: Shows median, quartiles, spread, and outliers together.
                                        # IMPACT:
                                        #   - Middle line = median
                                        #   - Box = IQR (Q1 to Q3)
                                        #   - Whiskers = range
                                        #   - Dots = outliers
                                        #   - Replacing with violinplot shows density shape too.

plt.title('Salary by Department')      # WHAT: Adds graph title.
                                        # WHY: Clearly explains graph meaning.
                                        # IMPACT: Missing title reduces interpretability.
plt.legend()
plt.show()                             # WHAT: Displays final visualization.
                                        # WHY: Required to render plot window.
                                        # IMPACT: Without it, graph may not appear.