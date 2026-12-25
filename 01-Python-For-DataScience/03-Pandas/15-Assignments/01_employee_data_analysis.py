import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.
# The older Series and DataFrame practice files in this folder stay as they are.

# Scenario:
# A company wants a short employee report.
# Some salary values were not entered.

employees = pd.DataFrame({
    "EmployeeID": [101, 102, 103, 104, 105, 106],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "City": ["Mumbai", "Pune", "Mumbai", "Delhi", "Pune", "Delhi"],
    "Salary": [50000, 45000, None, 55000, 40000, 70000],
    "Experience": [3, 2, 5, 4, 1, 6]
})

print("Starter Data:")
print(employees)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Show the shape, column names and missing-value count.
# 2. Show the first 3 rows and the last 2 rows.
# 3. Select Name, Department and Salary.
# 4. Fill missing Salary values with the average salary.
# 5. Show employees in IT with salary above 50000.
# 6. Add a Bonus column that is 10 percent of salary.
# 7. Show average salary and employee count by department.
# 8. Sort the final data by salary from high to low.

# Task 1
# TODO: Print shape, column names and missing-value count.

# Task 2
# TODO: Print the first 3 rows and the last 2 rows.

# Task 3
# TODO: Print Name, Department and Salary.

# Task 4
# TODO: Fill missing salary values and print the result.

# Task 5
# TODO: Print IT employees with salary above 50000.

# Task 6
# TODO: Add Bonus and print the result.

# Task 7
# TODO: Print average salary and employee count by department.

# Task 8
# TODO: Sort by salary from high to low and print the result.
