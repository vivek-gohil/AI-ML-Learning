import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# A manager wants employees sorted and ranked by pay.

employees = {
    "EmployeeID": [103, 101, 104, 102, 105],
    "Name": ["Priya", "Amit", "Sneha", "Rahul", "Karan"],
    "Department": ["IT", "HR", "IT", "HR", "Finance"],
    "Salary": [60000, 45000, 60000, 50000, 55000]
}

df = pd.DataFrame(employees)

print("Starter Data:")
print(df)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Sort employees by salary from high to low.
# 2. Sort by department A to Z, then by salary from high to low.
# 3. Sort by employee ID and reset the index so it starts at 0.
# 4. Add a salary rank where the highest salary gets rank 1.
# 5. Use the dense method so tied salaries share a rank
#    and the next rank does not skip a number.
# 6. Show only Name, Department, Salary and the dense rank.

# Task 1
# TODO: Sort by salary from high to low and print the result.

# Task 2
# TODO: Sort by department, then salary, and print the result.

# Task 3
# TODO: Sort by employee ID, reset the index, and print the result.

# Task 4
# TODO: Add a high-to-low salary rank and print the result.

# Task 5
# TODO: Add a dense salary rank and print the result.

# Task 6
# TODO: Print only the requested columns.
