import matplotlib.pyplot as plt

# A step plot preserves discrete changes instead of implying smooth transitions.
days = [1, 2, 3, 4, 5]
orders = [8, 8, 12, 12, 15]

plt.step(days, orders, where="post", linewidth=2)
plt.title("Daily Order Capacity")
plt.xlabel("Day")
plt.ylabel("Orders")
plt.show()
