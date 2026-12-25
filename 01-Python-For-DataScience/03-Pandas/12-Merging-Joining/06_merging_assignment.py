import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# Employee records, department locations and monthly salaries
# are stored in separate tables.

employees = pd.DataFrame({
    "EmployeeID": [101, 102, 103],
    "Name": ["Amit", "Rahul", "Priya"],
    "Department": ["IT", "HR", "Sales"]
})

departments = pd.DataFrame({
    "Department": ["IT", "HR", "Finance"],
    "Location": ["Mumbai", "Pune", "Delhi"]
})

january = pd.DataFrame({
    "EmployeeID": [101, 102],
    "Salary": [50000, 45000]
})

february = pd.DataFrame({
    "EmployeeID": [101, 103],
    "Salary": [50000, 60000]
})

print("Employees:")
print(employees)
print("\nDepartments:")
print(departments)
print("\nJanuary Salaries:")
print(january)
print("\nFebruary Salaries:")
print(february)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Stack January and February salaries into one table.
#    Add a fresh index.
# 2. Inner merge employees with departments.
# 3. Left merge employees with departments so every employee stays.
# 4. Set EmployeeID as the index in employees and January salaries,
#    then join them.
# 5. Explain in a comment which employee has no department location
#    after the left merge.

# Task 1
# TODO: Concatenate the salary tables and print the result.

# Task 2
# TODO: Inner merge employees and departments, then print the result.

# Task 3
# TODO: Left merge employees and departments, then print the result.

# Task 4
# TODO: Join employees and January salaries by EmployeeID and print the result.

# Task 5
# TODO: Add a short comment naming the employee with no location.
