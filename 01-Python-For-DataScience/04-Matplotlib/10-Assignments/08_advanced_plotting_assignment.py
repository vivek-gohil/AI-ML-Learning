import matplotlib.pyplot as plt

# Assignment: compare score distributions with a box and violin plot.
class_a = [55, 60, 62, 68, 70, 72, 78, 85]
class_b = [45, 52, 58, 64, 66, 70, 75, 80]
figure, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].boxplot([class_a, class_b], tick_labels=["A", "B"])
axes[0].set_title("Box Plot Comparison")
axes[1].violinplot([class_a, class_b], showmedians=True)
axes[1].set_xticks([1, 2], ["A", "B"])
axes[1].set_title("Violin Plot Comparison")
plt.tight_layout()
plt.show()
