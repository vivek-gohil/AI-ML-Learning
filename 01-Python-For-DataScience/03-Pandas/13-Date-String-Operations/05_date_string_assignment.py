import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# Order dates are stored as text, and customer names need cleaning.

orders = pd.DataFrame({
    "OrderID": [1, 2, 3, 4],
    "Customer": ["  amit sharma", "rahul patel  ", "PRIYA NAIR", "sneha kapur"],
    "City": ["mumbai", "pune", "delhi", "mumbai"],
    "OrderDate": ["2024-01-15", "2024-01-28", "2024-03-02", "2025-01-04"],
    "Amount": [25000, 4000, 18000, 30000]
})

print("Starter Data:")
print(orders)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Clean customer names: remove spaces and use title case.
# 2. Change city names to uppercase.
# 3. Convert OrderDate from text to a real date.
# 4. Add Year and Month columns.
# 5. Show orders placed in January 2024.
# 6. Show total amount by year.
# 7. Build a label column in the form "Customer - City".

# Task 1
# TODO: Clean customer names and print them.

# Task 2
# TODO: Change city names to uppercase and print them.

# Task 3
# TODO: Convert OrderDate and print the updated types.

# Task 4
# TODO: Add Year and Month columns and print the result.

# Task 5
# TODO: Print January 2024 orders.

# Task 6
# TODO: Print total amount by year.

# Task 7
# TODO: Add the label column and print it.
