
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

print("Original DataFrame:")
print(df)

# --------------------------------------------------
# 1. index - Get row index
# --------------------------------------------------

print("\nDataFrame Index:")
print(df.index)

# Default index starts from 0.
# RangeIndex represents 0 to 6.

# --------------------------------------------------
# 2. columns - Get column names
# --------------------------------------------------

print("\nDataFrame Columns:")
print(df.columns)

# Display column names one by one
print("\nIndividual Column Names:")

for column in df.columns:
    print(column)

# --------------------------------------------------
# 3. Change column names
# --------------------------------------------------

# Rename all columns by assigning a new list.
df.columns = [
    "Emp_ID",
    "Emp_Name",
    "Dept",
    "Emp_Salary",
    "Years_Experience"
]

print("\nDataFrame After Renaming Columns:")
print(df)

# --------------------------------------------------
# 4. Set EmployeeID as index
# --------------------------------------------------

# set_index() makes EmployeeID the row index.
# By default, it returns a new DataFrame.

df_custom = df.set_index("Emp_ID")

print("\nDataFrame With Custom Index:")
print(df_custom)

# Display the new index
print("\nCustom Index:")
print(df_custom.index)

# Original DataFrame remains unchanged
print("\nOriginal DataFrame:")
print(df)
