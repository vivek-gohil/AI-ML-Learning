import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# A store wants a summary of sales by city and category.

sales = {
    "City": ["Mumbai", "Mumbai", "Delhi", "Delhi", "Pune", "Mumbai"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics", "Electronics"],
    "Amount": [25000, 4000, 18000, 3500, 22000, 15000],
    "Quantity": [1, 2, 1, 3, 1, 2]
}

df = pd.DataFrame(sales)

print("Starter Data:")
print(df)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Show total sales amount by city.
# 2. Show the number of orders in each category.
# 3. Group by city and category, then show total amount.
# 4. For each city, show order count, average amount and maximum amount.
# 5. Add a column with the average amount of that row's city.
# 6. Keep only rows where Amount is above the city average.

# Task 1
# TODO: Print total sales amount by city.

# Task 2
# TODO: Print the number of orders in each category.

# Task 3
# TODO: Print total amount by city and category.

# Task 4
# TODO: Print count, average and maximum amount for each city.

# Task 5
# TODO: Add the city average to every row and print the result.

# Task 6
# TODO: Print rows with amount above the city average.
