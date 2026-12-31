import matplotlib.pyplot as plt

# A violin plot combines a box plot with the distribution's shape.
morning = [10, 12, 14, 15, 15, 18, 19, 20]
evening = [8, 9, 12, 16, 17, 19, 22, 24]

plt.violinplot([morning, evening], showmeans=True, showmedians=True)
plt.xticks([1, 2], ["Morning", "Evening"])
plt.title("Response Time Distribution")
plt.ylabel("Minutes")
plt.show()
