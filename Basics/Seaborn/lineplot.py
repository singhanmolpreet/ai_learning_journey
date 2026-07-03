import seaborn as sns
import matplotlib.pyplot as plt

tips=sns.load_dataset('tips')

print(tips.columns)
print(tips.head())
sns.lineplot(x=tips['total_bill'],y=tips['tip'])
plt.show()