import matplotlib.pyplot as plt
import pandas as pd

# A DataFrame plots each numeric column as a separate series.
sales = pd.DataFrame(
    {
        "Online": [40, 55, 65, 80],
        "Store": [50, 45, 58, 62],
    },
    index=["Q1", "Q2", "Q3", "Q4"],
)

sales.plot(kind="bar", title="Quarterly Sales by Channel")
plt.ylabel("Sales")
plt.show()
