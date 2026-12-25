
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Prepare sample Excel file
# --------------------------------------------------

# Create employee dataset.
employees = {
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000],
    "Experience": [3, 2, 5, 4, 1]
}

df = pd.DataFrame(employees)

# Create a data folder if it does not exist.
Path("data").mkdir(exist_ok=True)

# Create another dataset for the second sheet.
departments = {
    "DepartmentID": [1, 2, 3],
    "DepartmentName": ["IT", "HR", "Finance"],
    "Location": ["Mumbai", "Pune", "Nashik"]
}

df_departments = pd.DataFrame(departments)

# ExcelWriter allows us to write multiple sheets
# into a single Excel workbook.

with pd.ExcelWriter("data/employees.xlsx") as writer:

    df.to_excel(
        writer,
        sheet_name="Employees",
        index=False
    )

    df_departments.to_excel(
        writer,
        sheet_name="Departments",
        index=False
    )

# --------------------------------------------------
# 2. Read complete Excel sheet
# --------------------------------------------------

# read_excel() reads an Excel sheet and
# returns the data as a Pandas DataFrame.

df = pd.read_excel("data/employees.xlsx")

print("Employee Data:")
print(df)

# By default, Pandas reads the first sheet.

# --------------------------------------------------
# 3. Read a specific sheet
# --------------------------------------------------

# sheet_name specifies which Excel sheet to read.

df = pd.read_excel(
    "data/employees.xlsx",
    sheet_name="Departments"
)

print("\nDepartment Data:")
print(df)

# --------------------------------------------------
# 4. Read selected columns
# --------------------------------------------------

# usecols allows us to read only the required columns.

df = pd.read_excel(
    "data/employees.xlsx",
    sheet_name="Employees",
    usecols=["EmployeeID", "Name", "Salary"]
)

print("\nSelected Employee Columns:")
print(df)

# --------------------------------------------------
# 5. Read a limited number of rows
# --------------------------------------------------

# nrows specifies the number of rows to read.

df = pd.read_excel(
    "data/employees.xlsx",
    sheet_name="Employees",
    nrows=3
)

print("\nFirst 3 Employees:")
print(df)

# --------------------------------------------------
# 6. Set a column as the index
# --------------------------------------------------

# index_col makes the specified column
# the row index of the DataFrame.

df = pd.read_excel(
    "data/employees.xlsx",
    sheet_name="Employees",
    index_col="EmployeeID"
)

print("\nEmployeeID as Index:")
print(df)

# --------------------------------------------------
# 7. Read all sheets from Excel file
# --------------------------------------------------

# sheet_name=None reads all sheets.
# The result is a dictionary of DataFrames.
# Sheet names become dictionary keys.

all_sheets = pd.read_excel(
    "data/employees.xlsx",
    sheet_name=None
)

print("\nAll Excel Sheet Names:")
print(all_sheets.keys())

# Access Employees sheet.
print("\nEmployees Sheet:")
print(all_sheets["Employees"])

# Access Departments sheet.
print("\nDepartments Sheet:")
print(all_sheets["Departments"])
