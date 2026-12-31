from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Group a real-world-style employee dataset before visualizing it.
data_file = Path(__file__).parents[1] / "data" / "employee_data.csv"
employees = pd.read_csv(data_file)
department_salary = employees.groupby("department")["salary"].mean()

department_salary.plot(kind="bar", color="seagreen", title="Average Salary by Department")
plt.ylabel("Average Salary")
plt.xticks(rotation=0)
plt.show()
