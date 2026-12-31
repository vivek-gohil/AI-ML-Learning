import matplotlib.pyplot as plt

# rcParams changes default appearance settings for subsequent plots.
plt.rcParams.update(
    {
        "figure.figsize": (7, 4),
        "font.size": 11,
        "axes.titlesize": 16,
        "axes.grid": True,
    }
)

categories = ["A", "B", "C", "D"]
values = [8, 12, 9, 15]
plt.bar(categories, values, color="teal")
plt.title("Plot Configured with rcParams")
plt.show()
