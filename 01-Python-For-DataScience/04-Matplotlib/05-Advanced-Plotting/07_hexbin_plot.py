import matplotlib.pyplot as plt
import numpy as np

# Hexagonal bins show density when a scatter plot has many observations.
rng = np.random.default_rng(7)
x_values = rng.normal(size=1000)
y_values = x_values * 0.8 + rng.normal(size=1000)

hexagons = plt.hexbin(x_values, y_values, gridsize=25, cmap="Blues")
plt.colorbar(hexagons, label="Observation Count")
plt.title("Hexbin Density Plot")
plt.show()
