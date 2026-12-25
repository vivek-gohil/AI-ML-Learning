import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# A store recorded orders for two months.
# The manager wants a simple sales summary.

january = pd.DataFrame({
    "OrderID": [1, 2, 3],
    "OrderDate": ["2024-01-10", "2024-01-18", "2024-01-25"],
    "City": ["Mumbai", "Delhi", "Mumbai"],
    "Category": ["Electronics", "Clothing", "Grocery"],
    "Amount": [25000, 4000, 1200]
})

february = pd.DataFrame({
    "OrderID": [4, 5, 6],
    "OrderDate": ["2024-02-02", "2024-02-14", "2024-02-27"],
    "City": ["Pune", "Delhi", "Mumbai"],
    "Category": ["Electronics", "Grocery", "Electronics"],
    "Amount": [18000, 900, 22000]
})

print("January Orders:")
print(january)
print("\nFebruary Orders:")
print(february)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Stack the two month tables into one orders table.
# 2. Convert OrderDate to a real date and add a Month column.
# 3. Show total sales by city.
# 4. Show total sales by category.
# 5. Show orders from Mumbai or Delhi with amount above 5000.
# 6. Rank categories by total sales. The highest total gets rank 1.
# 7. Show the numeric summary of Amount.

# Task 1
# TODO: Concatenate the two tables and print the result.

# Task 2
# TODO: Convert the date, add Month and print the result.

# Task 3
# TODO: Print total sales by city.

# Task 4
# TODO: Print total sales by category.

# Task 5
# TODO: Print the filtered orders.

# Task 6
# TODO: Print category sales with rank.

# Task 7
# TODO: Print the numeric summary of Amount.
