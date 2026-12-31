import matplotlib.pyplot as plt

# subplots creates a figure with a grid of Axes.
figure, axes = plt.subplots(1, 2, figsize=(9, 4))
axes[0].plot([1, 2, 3], [2, 5, 4])
axes[0].set_title("Line Plot")
axes[1].bar(["A", "B", "C"], [4, 7, 3])
axes[1].set_title("Bar Plot")
plt.show()
