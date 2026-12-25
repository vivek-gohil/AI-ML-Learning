import pandas as pd

# Mini-project practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# A small retail shop wants a monthly sales review.
# Orders, product details and payments are stored separately.

orders = pd.DataFrame({
    "OrderID": [101, 102, 103, 104, 105, 106],
    "OrderDate": [
        "2024-01-08",
        "2024-01-19",
        "2024-02-03",
        "2024-02-16",
        "2024-03-04",
        "2024-03-21"
    ],
    "City": ["Mumbai", "Delhi", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "ProductID": ["P1", "P2", "P1", "P3", "P2", "P3"]
})

products = pd.DataFrame({
    "ProductID": ["P1", "P2", "P3"],
    "Product": ["Laptop", "Mouse", "Keyboard"],
    "Category": ["Electronics", "Accessories", "Accessories"],
    "Price": [75000, 800, 1500]
})

payments = pd.DataFrame({
    "OrderID": [101, 102, 104, 105, 106],
    "Status": ["Paid", "Paid", "Pending", "Paid", "Cancelled"]
})

print("Orders:")
print(orders)
print("\nProducts:")
print(products)
print("\nPayments:")
print(payments)

# --------------------------------------------------
# Project tasks
# --------------------------------------------------
# 1. Convert OrderDate to a real date.
# 2. Add Year and Month columns.
# 3. Merge orders with products. Keep every order.
# 4. Merge the result with payments. Keep every order.
# 5. Fill missing payment status with "Unknown".
# 6. Add an Amount column from Price.
# 7. Show total amount by month.
# 8. Show total amount by city and category.
# 9. Show only paid orders above 1000.
# 10. Export the final table to the Pandas data folder as a CSV file.

# Task 1
# TODO: Convert OrderDate and print the result.

# Task 2
# TODO: Add Year and Month, then print the result.

# Task 3
# TODO: Merge orders with products and print the result.

# Task 4
# TODO: Merge payments and print the result.

# Task 5
# TODO: Fill missing payment status and print the result.

# Task 6
# TODO: Add Amount and print the result.

# Task 7
# TODO: Print total amount by month.

# Task 8
# TODO: Print total amount by city and category.

# Task 9
# TODO: Print paid orders above 1000.

# Task 10
# TODO: Export the final table to the Pandas data folder.
