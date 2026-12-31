import matplotlib.pyplot as plt
import numpy as np

# Four axes compare different views of the same training data.
x_values = np.arange(1, 6)
y_values = np.array([3, 6, 4, 8, 7])
figure, axes = plt.subplots(2, 2, figsize=(9, 7))

axes[0, 0].plot(x_values, y_values)
axes[0, 0].set_title("Line")
axes[0, 1].bar(x_values, y_values)
axes[0, 1].set_title("Bar")
axes[1, 0].scatter(x_values, y_values)
axes[1, 0].set_title("Scatter")
axes[1, 1].hist(y_values, bins=4)
axes[1, 1].set_title("Histogram")
plt.show()
