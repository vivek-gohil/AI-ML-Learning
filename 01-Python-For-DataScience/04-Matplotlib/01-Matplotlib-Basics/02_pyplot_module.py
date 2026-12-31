import matplotlib.pyplot as plt

# pyplot provides stateful helper functions for common plotting tasks.
x_values = [1, 2, 3, 4]
y_values = [2, 4, 6, 8]

plt.scatter(x_values, y_values, color="purple")
plt.title("Using the pyplot Module")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()
