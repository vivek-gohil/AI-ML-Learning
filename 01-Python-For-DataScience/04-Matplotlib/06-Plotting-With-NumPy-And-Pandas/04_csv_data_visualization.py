from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Resolve the CSV relative to this script, independent of the terminal directory.
data_file = Path(__file__).parents[1] / "data" / "sales_data.csv"
sales = pd.read_csv(data_file)

sales.plot(x="month", y="revenue", kind="line", marker="o", title="CSV Revenue Trend")
plt.ylabel("Revenue")
plt.show()
