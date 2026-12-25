import pandas as pd

# Create a dataset with missing values.
employees = {
    "Name": ["Amit", "Rahul", None, "Sneha", "Karan"],
    "Department": ["IT", None, "IT", "Finance", None],
    "Salary": [50000, 45000, None, 55000, None],
    "Bonus": [5000, None, None, 4000, None]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Drop rows that contain any missing value
# --------------------------------------------------

# dropna() returns a new DataFrame.
# The original data stays unchanged.

print("\nDrop Rows With Any Missing Value:")
print(df.dropna())

# --------------------------------------------------
# 2. Drop rows only when every value is missing
# --------------------------------------------------

# how="all" drops a row only if all columns are missing.
# This data has no fully empty row, so every row stays.

print("\nDrop Rows Only When All Values Are Missing:")
print(df.dropna(how="all"))

# --------------------------------------------------
# 3. Drop rows based on selected columns
# --------------------------------------------------

# subset checks only the named columns.

print("\nDrop Rows With Missing Salary:")
print(df.dropna(subset=["Salary"]))

# --------------------------------------------------
# 4. Keep rows with enough present values
# --------------------------------------------------

# thresh=3 keeps rows that have at least 3 present values.

print("\nKeep Rows With at Least 3 Present Values:")
print(df.dropna(thresh=3))

# --------------------------------------------------
# 5. Drop columns that contain a missing value
# --------------------------------------------------

print("\nDrop Columns With Any Missing Value:")
print(df.dropna(axis=1))
