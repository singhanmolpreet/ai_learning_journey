import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

np.random.seed(42)  

df = pd.DataFrame({
    'Hours_Studied': np.random.randint(1, 10, 50),
    'Score': np.random.randint(40, 100, 50),
    'Group': np.random.choice(['A', 'B'], 50)
})
# WHAT: Creates a dataset with study hours, scores, and group labels.
# WHY: Needed to simulate real-world relational data.
# IMPACT: Without structured data, Seaborn cannot map variables.

sns.set_style("whitegrid")
# WHAT: Applies a clean background style.
# WHY: Improves readability of points and axes.
# IMPACT: Makes visualization look professional by default.

sns.scatterplot(data=df, x='Hours_Studied', y='Score', hue='Group', palette='Set2') 
# hue = what to color by (the grouping variable)
# palette = which colors to use 

# WHAT: Plots points where X=Hours_Studied and Y=Score.
# WHY: To observe relationship between study time and score.
# IMPACT: Each point represents one observation; patterns become visible.


plt.title("Study Hours vs Score")
plt.xlabel("Hours Studied")

plt.ylabel("Score")

plt.show()