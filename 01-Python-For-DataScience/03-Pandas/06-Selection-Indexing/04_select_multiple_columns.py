import pandas as pd

# Create an employee dataset.
employees = {
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000],
    "Experience": [3, 2, 5, 4, 1]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Select columns with a list of names
# --------------------------------------------------

# The list decides which columns are returned.
# The result is a DataFrame.

print("\nName and Salary:")
print(df[["Name", "Salary"]])

# --------------------------------------------------
# 2. Change the column order
# --------------------------------------------------

# The columns appear in the order written in the list.

print("\nSalary Before Name:")
print(df[["Salary", "Name", "Department"]])

# --------------------------------------------------
# 3. Select columns with loc
# --------------------------------------------------

# A colon means all rows.
# The list after the comma selects the columns.

print("\nSelected Columns Using loc:")
print(df.loc[:, ["EmployeeID", "Name", "Experience"]])

# --------------------------------------------------
# 4. Select columns with iloc
# --------------------------------------------------

# A colon means all rows.
# 1:4 means column positions 1, 2 and 3.

print("\nSelected Columns Using iloc:")
print(df.iloc[:, 1:4])

# --------------------------------------------------
# 5. Select columns that are not next to each other
# --------------------------------------------------

print("\nEmployeeID, Department and Experience:")
print(df.iloc[:, [0, 2, 4]])
