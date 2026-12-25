import pandas as pd

# Mini-project practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# A company wants an employee payroll review.
# Employee details and monthly pay are stored separately.
# Some names and salary values need cleaning.

employees = pd.DataFrame({
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["  amit sharma", "rahul patel  ", "PRIYA NAIR", "sneha kapur", "karan joshi"],
    "Department": ["IT", "HR", "IT", "FN", "HR"],
    "City": ["mumbai", "pune", "mumbai", "delhi", "pune"],
    "JoiningDate": [
        "2021-01-10",
        "2022-03-15",
        "2020-07-01",
        "2023-11-20",
        "2024-02-05"
    ]
})

pay = pd.DataFrame({
    "EmployeeID": [101, 102, 103, 104, 106],
    "Salary": ["50000", "45000", "unknown", "55000", "48000"]
})

print("Employees:")
print(employees)
print("\nPay:")
print(pay)

# --------------------------------------------------
# Project tasks
# --------------------------------------------------
# 1. Clean Name: remove extra spaces and use title case.
# 2. Change City to title case.
# 3. Map department codes: IT, HR and FN to full department names.
# 4. Convert JoiningDate to a real date and add JoiningYear.
# 5. Convert Salary to numbers. Invalid text should become missing.
# 6. Left merge employees with pay so every employee stays.
# 7. Fill missing Salary with the average salary.
# 8. Add a Bonus column that is 10 percent of salary.
# 9. Show average salary and employee count by department.
# 10. Show employees who joined after 1 January 2022 and earn 50000 or more.
# 11. Sort the final table by salary from high to low.
# 12. Export the final table to the Pandas data folder as an Excel file.

# Task 1
# TODO: Clean names and print them.

# Task 2
# TODO: Clean city names and print them.

# Task 3
# TODO: Map department codes and print them.

# Task 4
# TODO: Convert the joining date, add the year and print the result.

# Task 5
# TODO: Convert salary text to numbers and print the result.

# Task 6
# TODO: Left merge employees and pay, then print the result.

# Task 7
# TODO: Fill missing salary values and print the result.

# Task 8
# TODO: Add Bonus and print the result.

# Task 9
# TODO: Print average salary and employee count by department.

# Task 10
# TODO: Print the filtered employees.

# Task 11
# TODO: Sort by salary and print the result.

# Task 12
# TODO: Export the final table to the Pandas data folder.
