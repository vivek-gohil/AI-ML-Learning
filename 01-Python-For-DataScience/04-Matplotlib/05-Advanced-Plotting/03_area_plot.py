import matplotlib.pyplot as plt

# fill_between emphasizes the magnitude beneath a trend line.
months = [1, 2, 3, 4, 5, 6]
revenue = [12, 18, 15, 24, 28, 32]

plt.fill_between(months, revenue, color="skyblue", alpha=0.7)
plt.plot(months, revenue, color="navy")
plt.title("Revenue Area Plot")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()
