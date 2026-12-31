import matplotlib.pyplot as plt

# subplots_adjust sets the spaces between axes and figure edges.
figure, axes = plt.subplots(2, 1, figsize=(7, 5))
axes[0].plot([1, 2, 3], [4, 2, 5])
axes[0].set_title("First Plot")
axes[1].plot([1, 2, 3], [1, 3, 2])
axes[1].set_title("Second Plot")
plt.subplots_adjust(left=0.15, right=0.95, top=0.9, bottom=0.12, hspace=0.6)
plt.show()
