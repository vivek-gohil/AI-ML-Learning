import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "Sales"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 48000]
}

df = pd.DataFrame(employees, index=[101, 102, 103, 104, 105, 106])

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Select rows by a list of labels
# --------------------------------------------------

# loc can take a list when the labels are not in one slice.

print("\nEmployees 101, 104 and 106:")
print(df.loc[[101, 104, 106]])

# --------------------------------------------------
# 2. Select rows by a list of positions
# --------------------------------------------------

# iloc positions start at 0.
# Positions 0, 2 and 5 are the first, third and sixth rows.

print("\nRows at Positions 0, 2 and 5:")
print(df.iloc[[0, 2, 5]])

# --------------------------------------------------
# 3. Select a block of rows
# --------------------------------------------------

# loc includes the end label.
# iloc does not include the end position.

print("\nLabel Slice 102 to 104:")
print(df.loc[102:104])

print("\nPosition Slice 1 to 3:")
print(df.iloc[1:4])

# --------------------------------------------------
# 4. Select rows and columns together
# --------------------------------------------------

print("\nName and Salary for Selected Employees:")
print(df.loc[[103, 105, 106], ["Name", "Salary"]])

# --------------------------------------------------
# 5. Select the last few rows by position
# --------------------------------------------------

print("\nLast 3 Rows:")
print(df.iloc[-3:])
