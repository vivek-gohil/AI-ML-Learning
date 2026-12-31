from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Build two complementary views of the monthly sales dataset.
data_file = Path(__file__).parents[1] / "data" / "sales_data.csv"
sales = pd.read_csv(data_file)
figure, axes = plt.subplots(1, 2, figsize=(11, 4))

sales.plot(x="month", y="revenue", kind="line", marker="o", ax=axes[0])
axes[0].set(title="Monthly Revenue", ylabel="Revenue")
sales.plot(x="month", y="units_sold", kind="bar", ax=axes[1], legend=False)
axes[1].set(title="Units Sold", ylabel="Units")
axes[1].tick_params(axis="x", rotation=0)
figure.suptitle("Sales Performance Dashboard")
plt.tight_layout()
plt.show()
