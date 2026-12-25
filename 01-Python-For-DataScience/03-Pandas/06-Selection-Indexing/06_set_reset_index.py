import pandas as pd

# Create an employee dataset.
employees = {
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "City": ["Mumbai", "Pune", "Mumbai", "Delhi", "Pune"],
    "Salary": [50000, 45000, 60000, 55000, 40000]
}

df = pd.DataFrame(employees)

print("Original Data:")
print(df)

# --------------------------------------------------
# 1. Set one column as the index
# --------------------------------------------------

# set_index() moves a column into the row index.
# The original DataFrame is not changed unless we save the result.

df_by_id = df.set_index("EmployeeID")

print("\nEmployeeID as Index:")
print(df_by_id)

# --------------------------------------------------
# 2. Set two columns as the index
# --------------------------------------------------

df_by_dept_city = df.set_index(["Department", "City"])

print("\nDepartment and City as Index:")
print(df_by_dept_city)

# --------------------------------------------------
# 3. Reset the index
# --------------------------------------------------

# reset_index() moves the index back into a column.

print("\nIndex Moved Back to a Column:")
print(df_by_id.reset_index())

# --------------------------------------------------
# 4. Reset the index and drop the old labels
# --------------------------------------------------

# drop=True removes the old index instead of making it a column.

print("\nIndex Reset and Dropped:")
print(df_by_id.reset_index(drop=True))

# --------------------------------------------------
# 5. Use the new index with loc
# --------------------------------------------------

print("\nSelect Employee 103 After set_index:")
print(df_by_id.loc[103])
