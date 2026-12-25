import pandas as pd

# Create an order dataset.
orders = {
    "Category": ["Electronics", "Clothing", "Electronics", "Grocery", "Clothing", "Grocery"],
    "Amount": [25000, 4000, 18000, 1200, 3500, 900],
    "Quantity": [1, 3, 1, 5, 2, 4]
}

df = pd.DataFrame(orders)

print("Order Data:")
print(df)

# --------------------------------------------------
# 1. Common aggregation functions
# --------------------------------------------------

grouped = df.groupby("Category")

print("\nCount:")
print(grouped["Amount"].count())

print("\nSum:")
print(grouped["Amount"].sum())

print("\nAverage:")
print(grouped["Amount"].mean())

print("\nMinimum:")
print(grouped["Amount"].min())

print("\nMaximum:")
print(grouped["Amount"].max())

# --------------------------------------------------
# 2. Summarize more than one numeric column
# --------------------------------------------------

print("\nSum of Amount and Quantity:")
print(grouped[["Amount", "Quantity"]].sum())

# --------------------------------------------------
# 3. First and last row in each group
# --------------------------------------------------

# first() and last() use the current row order.

print("\nFirst Amount in Each Category:")
print(grouped["Amount"].first())

print("\nLast Amount in Each Category:")
print(grouped["Amount"].last())
