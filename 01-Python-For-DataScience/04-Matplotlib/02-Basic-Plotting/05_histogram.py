import matplotlib.pyplot as plt

# A histogram groups observations into ranges called bins.
ages = [19, 21, 22, 24, 25, 27, 29, 31, 32, 35, 38, 42, 45, 48, 52]

plt.hist(ages, bins=5, color="mediumpurple", edgecolor="black")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()
