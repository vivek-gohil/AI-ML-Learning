import matplotlib.pyplot as plt

# Color and line width distinguish multiple series.
months = ["Jan", "Feb", "Mar", "Apr"]
online = [40, 55, 60, 75]
store = [65, 58, 70, 68]

plt.plot(months, online, color="royalblue", linewidth=3, label="Online")
plt.plot(months, store, color="#f28e2b", linewidth=2, label="Store")
plt.title("Sales by Channel")
plt.legend()
plt.show()
