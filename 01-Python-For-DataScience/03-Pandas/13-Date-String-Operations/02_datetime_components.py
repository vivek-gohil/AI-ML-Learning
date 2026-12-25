import pandas as pd

# Create orders with real dates.
orders = pd.DataFrame({
    "OrderID": [1, 2, 3, 4],
    "OrderDate": pd.to_datetime([
        "2024-01-15",
        "2024-02-20",
        "2024-02-28",
        "2025-01-05"
    ]),
    "Amount": [25000, 4000, 18000, 900]
})

print("Orders:")
print(orders)

# --------------------------------------------------
# 1. Extract year, month and day
# --------------------------------------------------

# dt gives access to date parts.

orders["Year"] = orders["OrderDate"].dt.year
orders["Month"] = orders["OrderDate"].dt.month
orders["Day"] = orders["OrderDate"].dt.day

print("\nYear, Month and Day:")
print(orders)

# --------------------------------------------------
# 2. Extract the month name and weekday
# --------------------------------------------------

orders["MonthName"] = orders["OrderDate"].dt.month_name()
orders["Weekday"] = orders["OrderDate"].dt.day_name()

print("\nMonth Name and Weekday:")
print(orders[["OrderDate", "MonthName", "Weekday"]])

# --------------------------------------------------
# 3. Create a year-month label
# --------------------------------------------------

# This label is useful before grouping monthly sales.

orders["YearMonth"] = orders["OrderDate"].dt.to_period("M").astype(str)

print("\nYear-Month Label:")
print(orders[["OrderDate", "YearMonth"]])

# --------------------------------------------------
# 4. Group sales by month
# --------------------------------------------------

print("\nTotal Sales by Month:")
print(orders.groupby("YearMonth")["Amount"].sum())
