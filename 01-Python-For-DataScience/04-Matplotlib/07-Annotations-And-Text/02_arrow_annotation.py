import matplotlib.pyplot as plt

# annotate can connect explanatory text to a point with an arrow.
quarters = [1, 2, 3, 4]
revenue = [12, 18, 16, 28]

plt.plot(quarters, revenue, marker="o")
plt.annotate(
    "Sharpest increase",
    xy=(4, 28),
    xytext=(2.2, 25),
    arrowprops={"arrowstyle": "->", "color": "crimson"},
)
plt.title("Revenue with Arrow Annotation")
plt.show()
