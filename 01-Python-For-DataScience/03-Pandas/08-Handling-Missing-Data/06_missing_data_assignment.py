import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# A training team recorded attendance and scores.
# Some values were not entered.

records = {
    "Employee": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Department": ["IT", "HR", None, "Finance", "HR", "IT"],
    "AttendanceDays": [20, 18, 22, None, 15, 21],
    "Score": [78, None, 85, 90, None, 88]
}

df = pd.DataFrame(records)

print("Starter Data:")
print(df)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Show the missing-value mask.
# 2. Count missing values in each column.
# 3. Show only the rows that contain a missing value.
# 4. Drop rows where Score is missing.
# 5. Fill missing Department values with "Unknown".
# 6. Fill missing AttendanceDays with the column average.
# 7. Estimate the missing Score values with interpolate().

# Task 1
# TODO: Print the missing-value mask.

# Task 2
# TODO: Print the missing count for each column.

# Task 3
# TODO: Print rows that contain at least one missing value.

# Task 4
# TODO: Drop rows with a missing Score and print the result.

# Task 5
# TODO: Fill missing Department values with "Unknown" and print the result.

# Task 6
# TODO: Fill missing AttendanceDays with the average and print the result.

# Task 7
# TODO: Interpolate missing Score values and print the result.
