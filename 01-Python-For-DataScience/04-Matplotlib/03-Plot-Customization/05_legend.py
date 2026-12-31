import matplotlib.pyplot as plt

# Each labeled series is included automatically in the legend.
x_values = [1, 2, 3, 4]
plt.plot(x_values, [10, 12, 15, 18], marker="o", label="Product A")
plt.plot(x_values, [8, 11, 13, 14], marker="s", label="Product B")

plt.title("Product Comparison")
plt.legend(title="Product", loc="upper left")
plt.show()
