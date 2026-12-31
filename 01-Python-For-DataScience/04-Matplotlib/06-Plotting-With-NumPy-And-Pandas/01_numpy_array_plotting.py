import matplotlib.pyplot as plt
import numpy as np

# NumPy arrays provide evenly spaced values and vectorized calculations.
x_values = np.linspace(0, 2 * np.pi, 100)
sine_values = np.sin(x_values)
cosine_values = np.cos(x_values)

plt.plot(x_values, sine_values, label="Sine")
plt.plot(x_values, cosine_values, label="Cosine")
plt.title("Trigonometric Functions")
plt.legend()
plt.show()
