import pandas as pd

# Create an order dataset.
orders = {
    "OrderID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "City": ["Mumbai", "Delhi", "Mumbai", "Pune", "Delhi", "Mumbai", "Pune", "Delhi", "Mumbai", None],
    "Category": ["Electronics", "Clothing", "Electronics", "Grocery", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics"],
    "Status": ["Delivered", "Delivered", "Cancelled", "Delivered", "Pending", "Delivered", "Cancelled", "Pending", "Delivered", "Delivered"]
}

df = pd.DataFrame(orders)

print("Order Data:")
print(df)

# --------------------------------------------------
# 1. Count values in one column
# --------------------------------------------------

# value_counts() counts how many times each value appears.
# By default, the most common value comes first.

print("\nOrders by City:")
print(df["City"].value_counts())

# --------------------------------------------------
# 2. Count values in ascending order
# --------------------------------------------------

# ascending=True shows the smallest count first.

print("\nCity Counts in Ascending Order:")
print(df["City"].value_counts(ascending=True))

# --------------------------------------------------
# 3. Show counts as percentages
# --------------------------------------------------

# normalize=True converts counts into proportions.
# Multiply by 100 to read them as percentages.

print("\nCategory Share:")
print(df["Category"].value_counts(normalize=True) * 100)

# --------------------------------------------------
# 4. Include missing values in the count
# --------------------------------------------------

# By default, value_counts() skips missing values.
# dropna=False includes them.

print("\nCity Counts Without Missing Values:")
print(df["City"].value_counts())

print("\nCity Counts With Missing Values:")
print(df["City"].value_counts(dropna=False))

# --------------------------------------------------
# 5. Count combinations of two columns
# --------------------------------------------------

# Pass a list of columns to count pairs of values.

print("\nOrders by City and Status:")
print(df[["City", "Status"]].value_counts())

# --------------------------------------------------
# 6. Sort by the value name, not by the count
# --------------------------------------------------

# sort=False keeps the original order of appearance
# instead of sorting by count.

print("\nStatus Counts in Appearance Order:")
print(df["Status"].value_counts(sort=False))

# --------------------------------------------------
# 7. A simple business reading
# --------------------------------------------------

status_counts = df["Status"].value_counts()

print("\nSimple Reading:")
print("Most common status:", status_counts.idxmax())
print("Number of delivered orders:", status_counts["Delivered"])
