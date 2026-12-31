import matplotlib.pyplot as plt

# Assignment: place a trend and category comparison in a 1-by-2 layout.
months = ["Jan", "Feb", "Mar", "Apr"]
online = [40, 55, 65, 80]
store = [45, 50, 58, 62]
figure, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(months, online, marker="o", color="blue")
axes[0].set_title("Online Sales Trend")
axes[1].bar(months, store, color="green")
axes[1].set_title("Store Sales")
plt.tight_layout()
plt.show()
