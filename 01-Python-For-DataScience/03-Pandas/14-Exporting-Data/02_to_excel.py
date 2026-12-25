import pandas as pd
from pathlib import Path

# Save sample files in the Pandas data folder.
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(exist_ok=True)

# Create two related datasets.
employees = pd.DataFrame({
    "EmployeeID": [101, 102, 103],
    "Name": ["Amit", "Rahul", "Priya"],
    "Department": ["IT", "HR", "IT"],
    "Salary": [50000, 45000, 60000]
})

departments = pd.DataFrame({
    "Department": ["IT", "HR", "Finance"],
    "Location": ["Mumbai", "Pune", "Delhi"]
})

print("Employees:")
print(employees)

print("\nDepartments:")
print(departments)

# --------------------------------------------------
# 1. Export one sheet
# --------------------------------------------------

excel_path = DATA_DIR / "employees_export.xlsx"

employees.to_excel(excel_path, sheet_name="Employees", index=False)

print("\nExcel File Saved At:")
print(excel_path)

# --------------------------------------------------
# 2. Export several sheets
# --------------------------------------------------

# ExcelWriter lets us write more than one sheet
# into the same workbook.

with pd.ExcelWriter(excel_path) as writer:
    employees.to_excel(writer, sheet_name="Employees", index=False)
    departments.to_excel(writer, sheet_name="Departments", index=False)

# --------------------------------------------------
# 3. Read one sheet back
# --------------------------------------------------

print("\nEmployees Sheet Read Back:")
print(pd.read_excel(excel_path, sheet_name="Employees"))

print("\nDepartments Sheet Read Back:")
print(pd.read_excel(excel_path, sheet_name="Departments"))
