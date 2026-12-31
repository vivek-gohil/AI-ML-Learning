import matplotlib.pyplot as plt

# Limits control the visible range; ticks control labeled positions.
x_values = [0, 1, 2, 3, 4, 5]
y_values = [2, 4, 3, 7, 6, 9]

plt.plot(x_values, y_values, marker="o")
plt.xlim(0, 6)
plt.ylim(0, 10)
plt.xticks(range(0, 7))
plt.yticks(range(0, 11, 2))
plt.title("Custom Limits and Ticks")
plt.show()
