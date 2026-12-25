import pandas as pd

# Create an employee dataset.
employees = {
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 70000],
    "Experience": [3, 2, 5, 4, 1, 6]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Apply several functions to one column
# --------------------------------------------------

print("\nSalary Summary by Department:")
print(df.groupby("Department")["Salary"].agg(["min", "max", "mean"]))

# --------------------------------------------------
# 2. Use different functions for different columns
# --------------------------------------------------

# The dictionary key is the column.
# The dictionary value is the function, or a list of functions.

summary = df.groupby("Department").agg({
    "Salary": ["mean", "max"],
    "Experience": ["min", "mean"]
})

print("\nDifferent Summaries for Salary and Experience:")
print(summary)

# --------------------------------------------------
# 3. Give the result columns clear names
# --------------------------------------------------

named_summary = df.groupby("Department").agg(
    AverageSalary=("Salary", "mean"),
    HighestSalary=("Salary", "max"),
    EmployeeCount=("Salary", "count")
)

print("\nNamed Summary:")
print(named_summary)

# --------------------------------------------------
# 4. Reset the index after agg()
# --------------------------------------------------

print("\nNamed Summary as a Normal Table:")
print(named_summary.reset_index())
