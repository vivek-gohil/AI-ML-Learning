import matplotlib.pyplot as plt

# text places a direct label at a chosen data-coordinate position.
months = [1, 2, 3, 4, 5]
sales = [20, 35, 30, 50, 62]

plt.plot(months, sales, marker="o")
plt.text(5, 62, "Best month: 62", ha="right", va="bottom")
plt.title("Sales with Text Annotation")
plt.show()
