import pandas as pd

# Create an employee dataset.
employees = {
    "emp_id": [101, 102, 103, 104],
    "emp_name": ["Amit", "Rahul", "Priya", "Sneha"],
    "dept": ["IT", "HR", "IT", "Finance"],
    "salary": [50000, 45000, 60000, 55000]
}

df = pd.DataFrame(employees)

print("Original Data:")
print(df)

# --------------------------------------------------
# 1. Rename selected columns
# --------------------------------------------------

# rename() uses a dictionary.
# The key is the old name.
# The value is the new name.

renamed = df.rename(columns={
    "emp_id": "EmployeeID",
    "emp_name": "Name",
    "dept": "Department"
})

print("\nRenamed Columns:")
print(renamed)

# --------------------------------------------------
# 2. Rename all columns with a list
# --------------------------------------------------

# The list must have one name for each column.

df.columns = ["EmployeeID", "Name", "Department", "Salary"]

print("\nColumns Replaced With a List:")
print(df)

# --------------------------------------------------
# 3. Rename the index
# --------------------------------------------------

df_by_id = df.set_index("EmployeeID")

print("\nIndex Renamed:")
print(df_by_id.rename_axis("ID"))

# --------------------------------------------------
# 4. Clean column names
# --------------------------------------------------

# str.replace() can remove spaces.
# str.lower() can make names consistent.

messy = pd.DataFrame({
    "Employee Name": ["Amit"],
    "Monthly Salary": [50000]
})

messy.columns = messy.columns.str.replace(" ", "_").str.lower()

print("\nCleaned Column Names:")
print(messy)
