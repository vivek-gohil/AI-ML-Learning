from datetime import date

import matplotlib.pyplot as plt

# Matplotlib accepts Python date objects directly on an axis.
dates = [date(2026, 1, day) for day in [1, 5, 10, 15, 20]]
temperature = [18, 20, 19, 23, 25]

plt.plot(dates, temperature, marker="o")
plt.title("Temperature by Date")
plt.xlabel("Date")
plt.ylabel("Temperature (C)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
