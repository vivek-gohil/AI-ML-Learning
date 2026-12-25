import pandas as pd

# Create a sales dataset with missing values.
sales = {
    "OrderID": [1, 2, 3, 4, 5],
    "City": ["Mumbai", None, "Pune", "Delhi", None],
    "Amount": [25000, 4000, None, 18000, 900]
}

df = pd.DataFrame(sales)

print("Sales Data:")
print(df)

# --------------------------------------------------
# 1. isnull() is another name for isna()
# --------------------------------------------------

# isnull() and isna() do the same work.
# Both return True where the value is missing.

print("\nMissing Values Using isnull():")
print(df.isnull())

print("\nMissing Count Using isnull():")
print(df.isnull().sum())

# --------------------------------------------------
# 2. Find values that are present
# --------------------------------------------------

# notnull() returns True where the value is present.
# notna() does the same work.

print("\nPresent Values Using notnull():")
print(df.notnull())

print("\nPresent Count Using notna():")
print(df.notna().sum())

# --------------------------------------------------
# 3. Keep rows where Amount is present
# --------------------------------------------------

print("\nRows With Amount Present:")
print(df[df["Amount"].notnull()])

# --------------------------------------------------
# 4. Keep rows where City is missing
# --------------------------------------------------

print("\nRows With Missing City:")
print(df[df["City"].isnull()])
