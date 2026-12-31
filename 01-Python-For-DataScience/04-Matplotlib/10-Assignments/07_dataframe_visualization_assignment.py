import matplotlib.pyplot as plt
import pandas as pd

# Assignment: compare department averages from a DataFrame.
employees = pd.DataFrame(
    {
        "Department": ["IT", "HR", "Finance", "Sales"],
        "Salary": [76000, 58000, 71000, 64000],
    }
)

employees.plot(
    x="Department",
    y="Salary",
    kind="bar",
    color="steelblue",
    title="Average Salary by Department",
    legend=False,
)
plt.ylabel("Salary")
plt.xticks(rotation=0)
plt.show()
