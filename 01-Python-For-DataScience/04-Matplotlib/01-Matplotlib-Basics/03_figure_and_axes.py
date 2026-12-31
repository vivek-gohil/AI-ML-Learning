import matplotlib.pyplot as plt

# A Figure is the canvas and an Axes is one individual plotting area.
figure, axes = plt.subplots(figsize=(8, 4))
axes.plot([0, 1, 2, 3], [1, 3, 2, 5], marker="o")
axes.set(title="Figure and Axes", xlabel="Step", ylabel="Value")
axes.grid(True)
plt.show()
