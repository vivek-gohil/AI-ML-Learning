import pandas as pd

# Create employees and departments.
employees = pd.DataFrame({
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
# 1. Left merge
# --------------------------------------------------

# how="left" keeps every row from the left table.
# Sales has no match, so Location is missing for Sneha.

print("\nLeft Merge:")
print(pd.merge(employees, departments, on="Department", how="left"))

# --------------------------------------------------
# 2. Right merge
# --------------------------------------------------

# how="right" keeps every row from the right table.
# Finance has no employee, so Name is missing.

print("\nRight Merge:")
print(pd.merge(employees, departments, on="Department", how="right"))

# --------------------------------------------------
# 3. Outer merge
# --------------------------------------------------

# how="outer" keeps rows from both tables.
# Missing matches are shown as missing values.

print("\nOuter Merge:")
print(pd.merge(employees, departments, on="Department", how="outer"))
