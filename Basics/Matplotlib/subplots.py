import numpy as np
import matplotlib.pyplot as plt
np.random.seed(42)                      # WHAT: Fixes the random number generator seed.
                                        # WHY: Ensures reproducible results — same "random" numbers every run.
                                        # IMPACT: Remove this and your charts look different every execution.

months = ['Jan','Feb','Mar','Apr','May','Jun']
store_a = [200, 220, 195, 260, 310, 280]
store_b = [180, 210, 230, 200, 275, 300]

fig, axes = plt.subplots(              # WHAT: Creates a Figure and a 2×2 grid of Axes objects.
    nrows=2, ncols=2,                  # WHY: Explicit creation gives you control over every panel independently.
    figsize=(13, 9)                    # IMPACT: Without figsize, default is (6.4, 4.8) — too small for 4 panels.
)

# --- Line plot: trends over time ---
ax = axes[0,0]
ax.plot(months, store_a, marker='o', label='Store A', color='steelblue', linewidth=2)
                                        # WHAT: Draws connected points — standard time series plot.
                                        # WHY: marker='o' adds dots at data points — critical for sparse data.
                                        # IMPACT: Remove marker and you lose sight of actual data positions.
ax.plot(months, store_b, marker='s', label='Store B', color='coral', linewidth=2)
ax.set_title('Monthly Sales Trend')
ax.set_xlabel('Month')
ax.set_ylabel('Sales (₹)')
ax.legend()                             # WHAT: Renders the label= strings as a legend.
                                        # WHY: Without this, the two lines are indistinguishable.
                                        # IMPACT: On 5+ lines, legend becomes cluttered — use colorbar instead.
ax.grid(alpha=0.3)                      # WHAT: Adds gridlines at 30% opacity.
                                        # WHY: Subtle grid aids value reading without dominating the plot.
                                        # IMPACT: alpha=1.0 makes gridlines as bold as data lines — visual noise.

# --- Bar plot: category comparison ---
ax = axes[0,1]
x = np.arange(len(months))             # WHAT: [0,1,2,3,4,5] — numeric positions for bar centers.
                                        # WHY: Needed to offset two bar groups side by side.
                                        # IMPACT: Without this offset math, bars overlap completely.
width = 0.35
ax.bar(x - width/2, store_a, width, label='Store A', color='steelblue', alpha=0.8)
ax.bar(x + width/2, store_b, width, label='Store B', color='coral', alpha=0.8)
                                        # WHAT: Offset bars by ±half-width so they sit side by side.
                                        # WHY: Classic grouped bar chart pattern.
                                        # IMPACT: Same x position → bars stack or overlap depending on bottom= param.
ax.set_xticks(x)
ax.set_xticklabels(months)             # WHAT: Replaces 0,1,2,3 tick labels with month names.
                                        # WHY: Numeric ticks on a categorical axis are meaningless to readers.
                                        # IMPACT: Without this, x-axis shows 0.0, 1.0, 2.0...
ax.set_title('Sales by Month (Grouped)')
ax.legend()

# --- Scatter plot: relationship between two variables ---
ax = axes[1,0]
experience = np.random.randint(1, 15, 50)
salary = experience * 8000 + np.random.normal(0, 15000, 50)
                                        # WHAT: Simulates salary = f(experience) with noise.
                                        # WHY: Pure linear relationship would be a straight line — boring and unrealistic.
                                        # IMPACT: Increase noise std → weaker correlation, more scatter.
scatter = ax.scatter(experience, salary,
    c=salary,                           # WHAT: Colors each point by its salary value.
    cmap='viridis',                     # WHY: viridis is perceptually uniform — colorblind-safe.
                                        # IMPACT: Using 'jet' colormap misleads perception at extremes.
    alpha=0.7, edgecolors='white', linewidth=0.5)
fig.colorbar(scatter, ax=ax, label='Salary (₹)')
ax.set_title('Experience vs Salary')
ax.set_xlabel('Years of Experience')
ax.set_ylabel('Salary (₹)')

# --- Histogram: distribution shape ---
ax = axes[1,1]
scores = np.random.normal(loc=75, scale=10, size=200)
                                        # WHAT: 200 samples from a Normal distribution, mean=75, std=10.
                                        # WHY: Gives us a bell curve to demonstrate histogram shape.
                                        # IMPACT: Change loc=75 to loc=50 → bell shifts left visually.
ax.hist(scores, bins=20,                # WHAT: Divides data range into 20 equal bins, counts items per bin.
        color='steelblue', alpha=0.7,   # WHY: bins=20 balances detail vs noise; too few=blocky, too many=spiky.
        edgecolor='white')              # IMPACT: bins=5 hides distribution shape; bins=100 shows individual noise.
ax.axvline(scores.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {scores.mean():.1f}')
                                        # WHAT: Vertical line at the mean.
                                        # WHY: Visual anchor — shows where the center of mass is.
                                        # IMPACT: On a skewed distribution, mean ≠ median; this reveals that gap.
ax.set_title('Score Distribution')
ax.legend()

plt.tight_layout()
plt.show()