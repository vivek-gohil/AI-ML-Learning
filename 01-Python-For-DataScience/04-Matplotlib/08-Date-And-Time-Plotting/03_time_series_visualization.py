import matplotlib.pyplot as plt
import pandas as pd

# A pandas date range produces a realistic monthly time series.
dates = pd.date_range("2025-01-01", periods=12, freq="MS")
orders = [110, 125, 118, 140, 155, 148, 170, 185, 178, 195, 210, 225]
series = pd.Series(orders, index=dates)

series.plot(marker="o", title="Monthly Order Time Series")
plt.xlabel("Month")
plt.ylabel("Orders")
plt.tight_layout()
plt.show()
