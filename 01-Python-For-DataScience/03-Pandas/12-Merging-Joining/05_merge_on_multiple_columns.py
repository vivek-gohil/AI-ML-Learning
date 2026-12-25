import pandas as pd

# Create orders and payments.
# One column is not enough because the same order ID
# can appear in more than one year.
orders = pd.DataFrame({
    "OrderID": [1, 1, 2],
    "Year": [2023, 2024, 2024],
    "Amount": [25000, 18000, 9000]
})

payments = pd.DataFrame({
    "OrderID": [1, 1, 2],
    "Year": [2023, 2024, 2023],
    "Paid": ["Yes", "No", "Yes"]
})

print("Orders:")
print(orders)

print("\nPayments:")
print(payments)

# --------------------------------------------------
# 1. Merge on two columns
# --------------------------------------------------

# Both OrderID and Year must match.

print("\nInner Merge on OrderID and Year:")
print(pd.merge(orders, payments, on=["OrderID", "Year"], how="inner"))

# --------------------------------------------------
# 2. Left merge on two columns
# --------------------------------------------------

# The 2024 order 2 has no matching payment.

print("\nLeft Merge on OrderID and Year:")
print(pd.merge(orders, payments, on=["OrderID", "Year"], how="left"))

# --------------------------------------------------
# 3. Why one column would be wrong
# --------------------------------------------------

# Matching only OrderID repeats payment rows for each order year.

print("\nMerge on OrderID Only:")
print(pd.merge(orders, payments, on="OrderID", how="inner"))
