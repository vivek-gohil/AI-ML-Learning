from datetime import datetime

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

# DateFormatter controls how date tick labels appear.
dates = [
    datetime(2026, 1, 1, 9),
    datetime(2026, 1, 1, 12),
    datetime(2026, 1, 1, 15),
    datetime(2026, 1, 1, 18),
]
visitors = [40, 120, 90, 65]

axes = plt.gca()
axes.plot(dates, visitors, marker="o")
axes.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
plt.title("Visitors During the Day")
plt.xlabel("Time")
plt.ylabel("Visitors")
plt.show()
