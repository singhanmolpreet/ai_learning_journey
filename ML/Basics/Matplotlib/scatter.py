import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)

experience = np.random.randint(1, 15, 50)
salary = experience * 8000 + np.random.normal(0, 15000, 50)

plt.figure(figsize=(6,4))

scatter = plt.scatter(
    experience, salary,
    c=salary,
    cmap='viridis',
    alpha=0.7,
    edgecolors='white',
    linewidth=0.5
)

plt.colorbar(scatter, label='Salary (₹)')
plt.title('Experience vs Salary')
plt.xlabel('Years of Experience')
plt.ylabel('Salary (₹)')

plt.show()