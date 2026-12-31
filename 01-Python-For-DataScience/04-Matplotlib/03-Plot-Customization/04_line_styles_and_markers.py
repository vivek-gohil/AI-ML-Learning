import matplotlib.pyplot as plt

# Linestyle and marker options make series identifiable without color alone.
x_values = [1, 2, 3, 4, 5]
actual = [3, 5, 4, 8, 9]
target = [4, 4, 6, 7, 8]

plt.plot(x_values, actual, linestyle="-", marker="o", label="Actual")
plt.plot(x_values, target, linestyle="--", marker="s", label="Target")
plt.title("Actual and Target")
plt.legend()
plt.show()
