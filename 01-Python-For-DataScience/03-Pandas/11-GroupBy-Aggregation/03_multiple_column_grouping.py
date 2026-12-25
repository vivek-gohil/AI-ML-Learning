import pandas as pd

# Create an employee dataset.
employees = {
    "Department": ["IT", "IT", "HR", "HR", "IT", "Finance"],
    "City": ["Mumbai", "Pune", "Mumbai", "Pune", "Mumbai", "Delhi"],
    "Salary": [50000, 60000, 45000, 40000, 70000, 55000]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Group by two columns
# --------------------------------------------------

# The first column is the outer group.
# The second column is the group inside it.

print("\nAverage Salary by Department and City:")
print(df.groupby(["Department", "City"])["Salary"].mean())

# --------------------------------------------------
# 2. Count employees in each pair
# --------------------------------------------------

print("\nEmployee Count by Department and City:")
print(df.groupby(["Department", "City"]).size())

# --------------------------------------------------
# 3. Turn the group labels back into columns
# --------------------------------------------------

summary = (
    df.groupby(["Department", "City"])["Salary"]
    .mean()
    .reset_index(name="AverageSalary")
)

print("\nSummary as a Normal Table:")
print(summary)

# --------------------------------------------------
# 4. Group by two columns and show more than one summary
# --------------------------------------------------

print("\nSalary Count, Average and Maximum:")
print(df.groupby(["Department", "City"])["Salary"].agg(["count", "mean", "max"]))
