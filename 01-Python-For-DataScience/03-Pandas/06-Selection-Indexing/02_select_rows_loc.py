import pandas as pd

# Create an employee dataset.
# EmployeeID is used as the row label.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000]
}

df = pd.DataFrame(employees, index=[101, 102, 103, 104, 105])

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Select one row by label
# --------------------------------------------------

# loc uses the row label, not the position number.
# Here the label is the employee ID.

print("\nEmployee 103:")
print(df.loc[103])

# --------------------------------------------------
# 2. Select a slice of labels
# --------------------------------------------------

# A loc slice includes the end label.
# 101:103 means labels 101, 102 and 103.

print("\nEmployees 101 to 103:")
print(df.loc[101:103])

# --------------------------------------------------
# 3. Select one row and one column
# --------------------------------------------------

# The first value is the row label.
# The second value is the column name.

print("\nSalary of Employee 104:")
print(df.loc[104, "Salary"])

# --------------------------------------------------
# 4. Select one row and several columns
# --------------------------------------------------

print("\nName and Department of Employee 102:")
print(df.loc[102, ["Name", "Department"]])

# --------------------------------------------------
# 5. Select several rows and one column
# --------------------------------------------------

print("\nNames of Employees 101, 103 and 105:")
print(df.loc[[101, 103, 105], "Name"])
