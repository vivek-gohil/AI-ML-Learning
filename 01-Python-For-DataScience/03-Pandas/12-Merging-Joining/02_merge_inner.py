import pandas as pd

# Create employees and departments.
# Department is the common column.
employees = pd.DataFrame({
    "EmployeeID": [101, 102, 103, 104],
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Department": ["IT", "HR", "IT", "Sales"]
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
# 1. Inner merge
# --------------------------------------------------

# how="inner" keeps only matching values.
# Sales has no location, so Sneha is not included.
# Finance has no employee, so Finance is not included.

print("\nInner Merge on Department:")
print(pd.merge(employees, departments, on="Department", how="inner"))

# --------------------------------------------------
# 2. Merge when the common columns have different names
# --------------------------------------------------

department_codes = pd.DataFrame({
    "DeptName": ["IT", "HR"],
    "Manager": ["Neha", "Karan"]
})

print("\nInner Merge Using Different Column Names:")
print(pd.merge(
    employees,
    department_codes,
    left_on="Department",
    right_on="DeptName",
    how="inner"
))
