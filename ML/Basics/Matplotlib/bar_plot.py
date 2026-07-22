import matplotlib.pyplot as plt
import numpy as np

months = ['Jan','Feb','Mar','Apr','May','Jun']
store_a = [200, 220, 195, 260, 310, 280]
store_b = [180, 210, 230, 200, 275, 300]

x = np.arange(len(months))
width = 0.35

plt.figure(figsize=(6,4))

plt.bar(x - width/2, store_a, width, label='Store A', color='steelblue', alpha=0.8)
plt.bar(x + width/2, store_b, width, label='Store B', color='coral', alpha=0.8)

plt.xticks(x, months)
plt.title('Sales by Month (Grouped)')
plt.legend()

plt.show()