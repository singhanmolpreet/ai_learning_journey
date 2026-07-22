import matplotlib.pyplot as plt         # WHAT: Imports pyplot interface — the standard plotting API.
                                        # WHY: pyplot manages figure state and provides MATLAB-style convenience.
                                        # IMPACT: Without this alias, every call needs matplotlib.pyplot.X.

import numpy as np
import pandas as pd

# --- The right way: explicit Figure + Axes ---
fig, axes = plt.subplots(              # WHAT: Creates a Figure and a 2×2 grid of Axes objects.
    nrows=3, ncols=2,                  # WHY: Explicit creation gives you control over every panel independently.
    figsize=(12, 8)                    # IMPACT: Without figsize, default is (6.4, 4.8) — too small for 4 panels.
)

fig.suptitle('Sales Dashboard', fontsize=16, fontweight='bold')
                                        # WHAT: Sets a master title above all subplots.
                                        # WHY: suptitle sits above individual axes titles — no overlap.
                                        # IMPACT: Using axes[0,0].set_title() only titles one panel.

# axes is a 2D array: axes[row, col]
ax1 = axes[0, 0]                       # WHAT: Top-left panel.
ax2 = axes[0, 1]                       # WHAT: Top-right panel.
ax3 = axes[1, 0]                       # WHAT: Bottom-left panel.
ax4 = axes[1, 1]                       # WHAT: Bottom-right panel.
                                        # WHY: Named references prevent confusion in large dashboards.
                                        # IMPACT: Accessing axes[2,0] on a 2×2 grid raises IndexError.

plt.tight_layout()                      # WHAT: Auto-adjusts spacing so panels don't overlap.
                                        # WHY: Without this, titles and axis labels from adjacent plots collide.
                                        # IMPACT: Remove it and your subplot labels will clip into each other.
plt.show()