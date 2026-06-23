#Data Distribution 

import numpy as np

labels = np.random.choice(
    [0, 1, 2],        # pick from this list
    size=10,  # pick this many times
    p=[0.6, 0.3, 0.1]   # with these probabilities
)

print(labels)

