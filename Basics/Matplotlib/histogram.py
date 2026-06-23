import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)

scores = np.random.normal(loc=75, scale=10, size=200)

plt.figure(figsize=(6,4))

plt.hist(scores, bins=20, color='steelblue', alpha=0.7, edgecolor='white')

plt.axvline(scores.mean(), color='red', linestyle='--', linewidth=2,
            label=f'Mean: {scores.mean():.1f}')

plt.title('Score Distribution')
plt.legend()

plt.show()