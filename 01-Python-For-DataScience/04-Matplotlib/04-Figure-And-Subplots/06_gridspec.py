import matplotlib.pyplot as plt

# GridSpec allows axes to span different numbers of rows or columns.
figure = plt.figure(figsize=(9, 5))
grid = figure.add_gridspec(2, 2)
wide_top = figure.add_subplot(grid[0, :])
small_left = figure.add_subplot(grid[1, 0])
small_right = figure.add_subplot(grid[1, 1])

wide_top.plot([1, 2, 3, 4], [10, 18, 15, 25])
wide_top.set_title("Summary Trend")
small_left.bar(["A", "B"], [12, 18])
small_right.pie([60, 40], labels=["New", "Returning"], autopct="%1.0f%%")
plt.tight_layout()
plt.show()
