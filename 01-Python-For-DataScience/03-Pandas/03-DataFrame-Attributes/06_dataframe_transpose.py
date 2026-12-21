
import pandas as pd

# Create a small Employee dataset for easy understanding.
employees = {
    "EmployeeID": [101, 102, 103],
    "Name": ["Amit", "Rahul", "Priya"],
    "Department": ["IT", "HR", "Finance"],
    "Salary": [50000, 45000, 60000]
}

# Create DataFrame
df = pd.DataFrame(employees)

# Display original DataFrame
print("Original DataFrame:")
print(df)

# Original DataFrame:
#    EmployeeID   Name Department  Salary
# 0         101   Amit         IT   50000
# 1         102  Rahul         HR   45000
# 2         103  Priya    Finance  60000

# --------------------------------------------------
# 1. Transpose DataFrame
# --------------------------------------------------

# T exchanges rows and columns.
df_transposed = df.T

print("\nTransposed DataFrame:")
print(df_transposed)

# Original columns become row labels.
# Original row indexes become column labels.

# --------------------------------------------------
# 2. Compare original and transposed shapes
# --------------------------------------------------

print("\nOriginal Shape:")
print(df.shape)

print("\nTransposed Shape:")
print(df_transposed.shape)

# Original: 3 rows, 4 columns
# Transposed: 4 rows, 3 columns

# --------------------------------------------------
# 3. Access a value from transposed DataFrame
# --------------------------------------------------

print("\nAmit's Salary from Transposed DataFrame:")
print(df_transposed.loc["Salary", 0])

# Access a value using row and column labels.
