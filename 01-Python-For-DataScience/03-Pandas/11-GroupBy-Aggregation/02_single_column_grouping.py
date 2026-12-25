import pandas as pd

# Create a sales dataset.
sales = {
    "City": ["Mumbai", "Delhi", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "Product": ["Laptop", "Mouse", "Monitor", "Laptop", "Monitor", "Mouse"],
    "Amount": [75000, 800, 12000, 82000, 14000, 900]
}

df = pd.DataFrame(sales)

print("Sales Data:")
print(df)

# --------------------------------------------------
# 1. Group by one column and sum
# --------------------------------------------------

print("\nTotal Sales by City:")
print(df.groupby("City")["Amount"].sum())

# --------------------------------------------------
# 2. Group by one column and calculate several summaries
# --------------------------------------------------

print("\nSales Summary by Product:")
print(df.groupby("Product")["Amount"].agg(["count", "sum", "mean"]))

# --------------------------------------------------
# 3. Find the largest sale in each city
# --------------------------------------------------

print("\nLargest Sale by City:")
print(df.groupby("City")["Amount"].max())

# --------------------------------------------------
# 4. Sort the group result
# --------------------------------------------------

city_sales = df.groupby("City")["Amount"].sum().sort_values(ascending=False)

print("\nCities Sorted by Total Sales:")
print(city_sales)
