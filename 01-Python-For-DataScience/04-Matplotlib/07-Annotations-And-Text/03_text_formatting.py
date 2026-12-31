import matplotlib.pyplot as plt

# Font, color, alignment, and bounding-box options improve text emphasis.
plt.plot([1, 2, 3, 4], [5, 9, 7, 11], marker="o")
plt.text(
    2.5,
    10.5,
    "Target achieved",
    fontsize=12,
    fontweight="bold",
    color="darkgreen",
    bbox={"facecolor": "lightyellow", "edgecolor": "gold", "alpha": 0.9},
)
plt.title("Formatted Plot Text")
plt.show()
