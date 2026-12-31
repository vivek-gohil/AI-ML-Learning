import matplotlib.pyplot as plt
import pandas as pd

# Series.plot uses the Series index as the default x-axis labels.
sales = pd.Series(
    [120, 145, 160, 190, 210],
    index=["Jan", "Feb", "Mar", "Apr", "May"],
    name="Sales",
)

sales.plot(kind="line", marker="o", title="Monthly Sales from a Series")
plt.ylabel("Sales")
plt.show()
