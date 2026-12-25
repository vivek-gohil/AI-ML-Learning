import pandas as pd

# Create orders across several months.
orders = pd.DataFrame({
    "OrderID": [1, 2, 3, 4, 5, 6],
    "OrderDate": pd.to_datetime([
        "2024-01-15",
        "2024-02-10",
        "2024-02-28",
        "2024-03-05",
        "2024-06-18",
        "2025-01-02"
    ]),
    "Amount": [25000, 4000, 18000, 900, 12000, 30000]
})

print("Orders:")
print(orders)

# --------------------------------------------------
# 1. Filter after a date
# --------------------------------------------------

print("\nOrders After 1 March 2024:")
print(orders[orders["OrderDate"] > "2024-03-01"])

# --------------------------------------------------
# 2. Filter between two dates
# --------------------------------------------------

# between() includes both end dates.

february = orders["OrderDate"].between("2024-02-01", "2024-02-29")

print("\nFebruary 2024 Orders:")
print(orders[february])

# --------------------------------------------------
# 3. Filter by year
# --------------------------------------------------

print("\nOrders in 2024:")
print(orders[orders["OrderDate"].dt.year == 2024])

# --------------------------------------------------
# 4. Filter by month and amount
# --------------------------------------------------

selected = (orders["OrderDate"].dt.month == 1) & (orders["Amount"] >= 20000)

print("\nJanuary Orders of 20000 or More:")
print(orders[selected])
