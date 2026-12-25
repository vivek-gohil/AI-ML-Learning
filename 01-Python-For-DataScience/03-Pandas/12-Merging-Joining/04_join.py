import pandas as pd

# join() matches rows by the index.
employees = pd.DataFrame(
    {
        "Name": ["Amit", "Rahul", "Priya"],
        "Department": ["IT", "HR", "IT"]
    },
    index=[101, 102, 103]
)

salaries = pd.DataFrame(
    {"Salary": [50000, 45000, 60000]},
    index=[101, 102, 104]
)

employees.index.name = "EmployeeID"
salaries.index.name = "EmployeeID"

print("Employees:")
print(employees)

print("\nSalaries:")
print(salaries)

# --------------------------------------------------
# 1. Left join by index
# --------------------------------------------------

# The default join keeps every row from the left table.
# Employee 103 has no salary.
# Employee 104 is not in the left table, so that salary is left out.

print("\nLeft Join:")
print(employees.join(salaries))

# --------------------------------------------------
# 2. Inner join by index
# --------------------------------------------------

# how="inner" keeps only index labels found in both tables.

print("\nInner Join:")
print(employees.join(salaries, how="inner"))

# --------------------------------------------------
# 3. Outer join by index
# --------------------------------------------------

print("\nOuter Join:")
print(employees.join(salaries, how="outer"))
