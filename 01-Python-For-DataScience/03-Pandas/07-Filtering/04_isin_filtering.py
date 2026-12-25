import pandas as pd

# Create an order dataset.
orders = {
    "OrderID": [1, 2, 3, 4, 5, 6],
    "City": ["Mumbai", "Delhi", "Pune", "Mumbai", "Chennai", "Delhi"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery"],
    "Amount": [25000, 4000, 1200, 18000, 3500, 900]
}

df = pd.DataFrame(orders)

print("Order Data:")
print(df)

# --------------------------------------------------
# 1. Keep values that are in a list
# --------------------------------------------------

# isin() checks whether each value is present in a list.
# It is easier than writing many OR conditions.

print("\nOrders From Mumbai or Delhi:")
print(df[df["City"].isin(["Mumbai", "Delhi"])])

# --------------------------------------------------
# 2. Keep several categories
# --------------------------------------------------

print("\nElectronics and Clothing Orders:")
print(df[df["Category"].isin(["Electronics", "Clothing"])])

# --------------------------------------------------
# 3. Remove values that are in a list
# --------------------------------------------------

# ~ reverses the isin() result.

print("\nOrders Not From Mumbai or Delhi:")
print(df[~df["City"].isin(["Mumbai", "Delhi"])])

# --------------------------------------------------
# 4. Combine isin() with another condition
# --------------------------------------------------

selected = df["Category"].isin(["Electronics", "Clothing"]) & (df["Amount"] > 5000)

print("\nLarge Electronics or Clothing Orders:")
print(df[selected])
