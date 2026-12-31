import matplotlib.pyplot as plt

# Connect ordered data points to show a trend over time.
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
temperatures = [24, 26, 23, 27, 28]

plt.plot(days, temperatures, marker="o")
plt.title("Daily Temperature")
plt.xlabel("Day")
plt.ylabel("Temperature (C)")
plt.grid(True)
plt.show()
