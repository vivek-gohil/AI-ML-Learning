import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# Employee records were exported with short column names
# and some values that need cleaning.

records = {
    "emp_id": ["101", "102", "103", "104"],
    "emp_name": ["  amit sharma", "rahul patel  ", "PRIYA NAIR", "sneha-kapur"],
    "dept_code": ["IT", "HR", "FN", "IT"],
    "salary_text": ["50000", "45000", "60000", "unknown"]
}

df = pd.DataFrame(records)

print("Starter Data:")
print(df)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Rename emp_id, emp_name and dept_code to clear names.
# 2. Clean employee names: remove extra spaces and use title case.
# 3. Replace the hyphen in names with a space.
# 4. Map department codes: IT, HR and FN to full department names.
# 5. Convert salary text to numbers. Invalid text should become missing.
# 6. Add a Bonus column that is 10 percent of salary.
# 7. Drop the original salary text column after the conversion.

# Task 1
# TODO: Rename the columns and print the result.

# Task 2
# TODO: Clean the employee names and print them.

# Task 3
# TODO: Replace hyphens in names and print them.

# Task 4
# TODO: Map department codes to full names and print them.

# Task 5
# TODO: Convert salary text to numbers and print the result.

# Task 6
# TODO: Add a Bonus column and print the result.

# Task 7
# TODO: Drop the original salary text column and print the final data.
