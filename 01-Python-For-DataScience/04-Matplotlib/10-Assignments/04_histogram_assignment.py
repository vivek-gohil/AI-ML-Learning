import matplotlib.pyplot as plt

# Assignment: visualize the distribution of twenty customer ages.
ages = [18, 20, 22, 23, 25, 27, 28, 30, 31, 33, 35, 38, 40, 42, 45, 48, 50, 52, 56, 60]

plt.hist(ages, bins=7, color="orange", edgecolor="black")
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.show()
