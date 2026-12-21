
import pandas as pd

# ----------------------------------------
# 1. Create a Series
# ----------------------------------------

sales = pd.Series(
    [1000, 2000, 3000, 4000, 5000],
    index=["Laptop", "Mobile", "Tablet", "Monitor", "Keyboard"],
    name="Sales"
)

print("Original Sales:")
print(sales)


# ----------------------------------------
# 2. Arithmetic operations
# ----------------------------------------

print("\nAddition:")
print(sales + 500)

print("\nSubtraction:")
print(sales - 200)

print("\nMultiplication:")
print(sales * 2)

print("\nDivision:")
print(sales / 2)


# ----------------------------------------
# 3. Business calculation
# ----------------------------------------

print("\nSales after 10% increase:")
print(sales * 1.10)

print("\nSales after 10% discount:")
print(sales * 0.90)


# ----------------------------------------
# 4. Operations between two Series
# ----------------------------------------

sales_january = pd.Series(
    [1000, 2000, 3000],
    index=["Laptop", "Mobile", "Tablet"]
)

sales_february = pd.Series(
    [1500, 2500, 3500],
    index=["Laptop", "Mobile", "Tablet"]
)

print("\nTotal sales:")
print(sales_january + sales_february)


# ----------------------------------------
# 5. Series with different indexes
# ----------------------------------------

sales_january = pd.Series(
    [1000, 2000, 3000],
    index=["Laptop", "Mobile", "Tablet"]
)

sales_february = pd.Series(
    [1500, 2500, 4000],
    index=["Laptop", "Mobile", "Monitor"]
)

print("\nAddition with different indexes:")
print(sales_january + sales_february)


# ----------------------------------------
# 6. Handling missing indexes
# ----------------------------------------

print("\nAddition using fill_value:")
print(
    sales_january.add(
        sales_february,
        fill_value=0
    )
)


# ----------------------------------------
# 7. Comparison operations
# ----------------------------------------

print("\nSales greater than 3000:")
print(sales > 3000)

print("\nSales equal to 3000:")
print(sales == 3000)

print("\nSales not equal to 3000:")
print(sales != 3000)


# ----------------------------------------
# 8. Filtering using comparison
# ----------------------------------------

print("\nProducts with sales above 3000:")
print(sales[sales > 3000])


# ----------------------------------------
# 9. Useful Series methods
# ----------------------------------------

values = pd.Series([10.456, 20.789, -30.123])

print("\nAbsolute values:")
print(values.abs())

print("\nRounded values:")
print(values.round(2))
