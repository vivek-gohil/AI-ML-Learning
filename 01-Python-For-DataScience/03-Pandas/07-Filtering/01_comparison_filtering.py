import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 70000],
    "Experience": [3, 2, 5, 4, 1, 6]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Filter with greater than
# --------------------------------------------------

# The condition returns True or False for each row.
# Pandas keeps the rows where the condition is True.

print("\nSalary Greater Than 50000:")
print(df[df["Salary"] > 50000])

# --------------------------------------------------
# 2. Filter with equal to
# --------------------------------------------------

print("\nIT Department:")
print(df[df["Department"] == "IT"])

# --------------------------------------------------
# 3. Filter with not equal to
# --------------------------------------------------

print("\nEmployees Not in HR:")
print(df[df["Department"] != "HR"])

# --------------------------------------------------
# 4. Filter with less than or equal to
# --------------------------------------------------

print("\nExperience 3 Years or Less:")
print(df[df["Experience"] <= 3])

# --------------------------------------------------
# 5. Save a filter in a variable
# --------------------------------------------------

# This makes the condition easier to read.

high_salary = df["Salary"] >= 55000

print("\nTrue or False Mask:")
print(high_salary)

print("\nRows Matching the Mask:")
print(df[high_salary])
