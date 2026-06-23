# A mean tells you the center. 
# But two datasets can have the same mean and look completely different — one flat, one spiky, one skewed. 
# Descriptive statistics give you numbers. The distribution shape tells you the story those numbers are hiding.

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

np.random.seed(0)

normal_data = np.random.normal(50, 10, 1000)
skewed_data = np.random.exponential(scale=20, size=1000)
                                        # WHAT: Exponential distribution — always right-skewed (long right tail).
                                        # WHY: Common in real data: time between events, income, bug frequency.
                                        # IMPACT: Mean >> median here — mean is pulled right by the long tail.

def describe_distribution(data, name): # WHAT: Custom function to print key statistics.
                                        # WHY: pd.Series.describe() misses skewness and kurtosis.
                                        # IMPACT: Without skew/kurt, you can't distinguish normal from skewed.
    s = pd.Series(data)
    print(f"\n--- {name} ---")
    print(f"Mean:     {s.mean():.2f}")
    print(f"Median:   {s.median():.2f}")
    print(f"Std Dev:  {s.std():.2f}")
    print(f"Skewness: {s.skew():.2f}")
                                        # WHAT: Skewness measures asymmetry of the distribution.
                                        # WHY: >0 = right tail; <0 = left tail; ~0 = symmetric.
                                        # IMPACT: Highly skewed features need log transform before model training.
    print(f"Kurtosis: {s.kurt():.2f}")
                                        # WHAT: Kurtosis measures how heavy the tails are vs a normal distribution.
                                        # WHY: High kurtosis = extreme outliers are common (heavy tails).
                                        # IMPACT: High-kurtosis features cause gradient instability in neural nets.

describe_distribution(normal_data, "Normal Distribution")
describe_distribution(skewed_data, "Skewed Distribution")

# Visual comparison
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
for ax, data, title in zip(axes,
                            [normal_data, skewed_data],
                            ['Normal (skew≈0)', 'Skewed (skew>0)']):
    ax.hist(data, bins=40, color='steelblue', alpha=0.7, edgecolor='white')
    ax.axvline(np.mean(data), color='red', linestyle='--', label='Mean')
    ax.axvline(np.median(data), color='green', linestyle='--', label='Median')
                                        # WHAT: Two vertical lines — mean in red, median in green.
                                        # WHY: Gap between them is the visual signature of skew.
                                        # IMPACT: In normal data they overlap; in skewed data they diverge visibly.
    ax.set_title(title)
    ax.legend()

plt.tight_layout()
plt.show()