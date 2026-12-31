import matplotlib.pyplot as plt

# A box plot summarizes the median, spread, and possible outliers.
class_a = [45, 50, 55, 60, 62, 65, 68, 90]
class_b = [40, 48, 52, 58, 61, 66, 70, 72]

plt.boxplot([class_a, class_b], tick_labels=["Class A", "Class B"])
plt.title("Exam Score Distribution")
plt.ylabel("Score")
plt.show()
