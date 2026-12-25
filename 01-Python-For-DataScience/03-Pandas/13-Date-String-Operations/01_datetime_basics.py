import pandas as pd

# Create orders with dates stored as text.
orders = pd.DataFrame({
    "OrderID": [1, 2, 3, 4],
    "OrderDate": ["2024-01-15", "15/02/2024", "2024-03-01", "05-04-2024"],
    "Amount": [25000, 4000, 18000, 900]
})

print("Original Orders:")
print(orders)
print("\nOriginal Date Type:")
print(orders["OrderDate"].dtype)

# --------------------------------------------------
# 1. Convert one date format
# --------------------------------------------------

# to_datetime() converts text into a real date.
# format tells Pandas the exact pattern.

january = pd.to_datetime("2024-01-15", format="%Y-%m-%d")

print("\nOne Converted Date:")
print(january)

# --------------------------------------------------
# 2. Convert a column that uses one format
# --------------------------------------------------

clean_dates = pd.Series(["2024-01-15", "2024-02-15", "2024-03-01"])

print("\nColumn Converted With a Format:")
print(pd.to_datetime(clean_dates, format="%Y-%m-%d"))

# --------------------------------------------------
# 3. Convert mixed common date formats
# --------------------------------------------------

# format="mixed" allows more than one common pattern.
# dayfirst=True reads 15/02/2024 as 15 February.

orders["OrderDate"] = pd.to_datetime(
    orders["OrderDate"],
    format="mixed",
    dayfirst=True
)

print("\nConverted Order Dates:")
print(orders)

print("\nUpdated Date Type:")
print(orders["OrderDate"].dtype)

# --------------------------------------------------
# 4. Create a date range
# --------------------------------------------------

print("\nFirst 5 Days of January 2024:")
print(pd.date_range("2024-01-01", periods=5, freq="D"))
