import matplotlib.pyplot as plt

# tight_layout automatically prevents labels and titles from overlapping.
figure, axes = plt.subplots(1, 2, figsize=(9, 4))
axes[0].bar(["North", "South", "East"], [40, 55, 35])
axes[0].set(title="Region Sales", ylabel="Sales")
axes[1].plot([1, 2, 3, 4], [10, 15, 12, 20])
axes[1].set(title="Quarterly Growth", xlabel="Quarter")
figure.suptitle("Dashboard Layout")
plt.tight_layout()
plt.show()
