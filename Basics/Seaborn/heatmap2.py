import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
print(tips.head(5))
corr1 = tips.corr(numeric_only=True)
print(corr1)

sns.heatmap(corr1, annot=True, cmap="coolwarm")
plt.show()