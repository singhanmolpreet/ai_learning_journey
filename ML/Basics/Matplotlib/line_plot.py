import matplotlib.pyplot as plt

months = ['Jan','Feb','Mar','Apr','May','Jun']
store_a = [200, 220, 195, 260, 310, 280]
store_b = [180, 210, 230, 200, 275, 300]

plt.figure(figsize=(6,4))

plt.plot(months, store_a, marker='o', label='Store A', color='steelblue', linewidth=2)
plt.plot(months, store_b, marker='s', label='Store B', color='coral', linewidth=2)

plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales (₹)')
plt.legend()
plt.grid(alpha=0.3)

plt.show()