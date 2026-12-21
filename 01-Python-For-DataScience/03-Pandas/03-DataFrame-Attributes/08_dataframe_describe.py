
import pandas as pd

# Create Employee dataset
employees = {
    "EmployeeID": [101, 102, 103, 104, 105, 106, 107],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha", "Raj"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 70000, 65000],
    "Experience": [3, 2, 5, 4, 1, 6, 7]
}

# Create DataFrame
df = pd.DataFrame(employees)

print("Employee DataFrame:")
print(df)

# --------------------------------------------------
# 1. Statistical summary of numeric columns
# --------------------------------------------------

print("\nNumeric Statistical Summary:")
print(df.describe())

# By default, describe() includes numeric columns.
# It displays count, mean, std, min, quartiles and max.

# --------------------------------------------------
# 2. Statistical summary of all columns
# --------------------------------------------------

print("\nComplete Statistical Summary:")
print(df.describe(include="all"))

# include="all" includes both numeric and
# non-numeric columns.

# For categorical columns, Pandas may display:
# count, unique, top and freq.

# --------------------------------------------------
# 3. Describe only Salary column
# --------------------------------------------------

print("\nSalary Statistical Summary:")
print(df["Salary"].describe())

# --------------------------------------------------
# 4. Describe only Experience column
# --------------------------------------------------

print("\nExperience Statistical Summary:")
print(df["Experience"].describe())

# --------------------------------------------------
# 5. Calculate average salary separately
# --------------------------------------------------

print("\nAverage Salary:")
print(df["Salary"].mean())

# --------------------------------------------------
# 6. Calculate median salary separately
# --------------------------------------------------

print("\nMedian Salary:")
print(df["Salary"].median())

# --------------------------------------------------
# 7. Calculate maximum and minimum salary
# --------------------------------------------------

print("\nMaximum Salary:")
print(df["Salary"].max())

print("\nMinimum Salary:")
print(df["Salary"].min())
