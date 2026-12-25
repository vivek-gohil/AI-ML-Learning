import pandas as pd

# Create an employee dataset.
employees = {
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Select one row by position
# --------------------------------------------------

# iloc uses the position, starting at 0.
# Position 0 is the first row.

print("\nFirst Row:")
print(df.iloc[0])

# --------------------------------------------------
# 2. Select a slice of positions
# --------------------------------------------------

# An iloc slice does not include the end position.
# 0:3 means positions 0, 1 and 2.

print("\nFirst 3 Rows:")
print(df.iloc[0:3])

# --------------------------------------------------
# 3. Select a row from the end
# --------------------------------------------------

# -1 means the last row.

print("\nLast Row:")
print(df.iloc[-1])

# --------------------------------------------------
# 4. Select one cell by position
# --------------------------------------------------

# The first number is the row position.
# The second number is the column position.
# Salary is column position 3.

print("\nSalary in Row 2:")
print(df.iloc[2, 3])

# --------------------------------------------------
# 5. Select several rows and columns by position
# --------------------------------------------------

print("\nName and Department for the First 2 Rows:")
print(df.iloc[0:2, 1:3])
