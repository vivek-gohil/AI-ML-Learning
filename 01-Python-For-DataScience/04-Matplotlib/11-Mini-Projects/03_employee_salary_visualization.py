from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Compare salary distributions and the salary-experience relationship.
data_file = Path(__file__).parents[1] / "data" / "employee_data.csv"
employees = pd.read_csv(data_file)
department_salary = [
    employees.loc[employees["department"] == department, "salary"]
    for department in sorted(employees["department"].unique())
]
figure, axes = plt.subplots(1, 2, figsize=(11, 4))

axes[0].boxplot(department_salary, tick_labels=sorted(employees["department"].unique()))
axes[0].set(title="Salary by Department", ylabel="Salary")
axes[1].scatter(
    employees["experience_years"],
    employees["salary"],
    color="darkblue",
    s=70,
)
axes[1].set(title="Salary vs Experience", xlabel="Experience (Years)", ylabel="Salary")
plt.tight_layout()
plt.show()
