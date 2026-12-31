import matplotlib.pyplot as plt

# A light grid supports accurate visual comparison of values.
years = [2021, 2022, 2023, 2024, 2025]
profit = [20, 28, 35, 42, 55]

plt.plot(years, profit, marker="o")
plt.grid(True, axis="y", linestyle="--", alpha=0.6)
plt.title("Annual Profit")
plt.show()
