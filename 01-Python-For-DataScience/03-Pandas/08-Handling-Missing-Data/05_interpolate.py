import pandas as pd

# Create daily sales with a few missing days.
sales = pd.DataFrame({
    "Day": [1, 2, 3, 4, 5, 6],
    "Sales": [100, None, None, 160, 180, None]
})

print("Daily Sales:")
print(sales)

# --------------------------------------------------
# 1. Fill missing numbers by linear estimate
# --------------------------------------------------

# interpolate() estimates a missing number from nearby values.
# It works on numeric data.
# The original DataFrame is not changed.

print("\nLinear Interpolation:")
print(sales["Sales"].interpolate())

# --------------------------------------------------
# 2. Limit how many missing values are filled
# --------------------------------------------------

# limit=1 fills only one missing value in a gap.

print("\nFill Only One Missing Value in Each Gap:")
print(sales["Sales"].interpolate(limit=1))

# --------------------------------------------------
# 3. Choose the direction of the limit
# --------------------------------------------------

# limit_direction="backward" starts from the later value.

print("\nLimited Backward Interpolation:")
print(sales["Sales"].interpolate(limit=1, limit_direction="backward"))

# --------------------------------------------------
# 4. Save the filled column
# --------------------------------------------------

sales["SalesFilled"] = sales["Sales"].interpolate()

print("\nOriginal and Filled Sales:")
print(sales)

# --------------------------------------------------
# 5. Interpolation is not the same as fillna(0)
# --------------------------------------------------

# fillna(0) puts a fixed value.
# interpolate() estimates a value between known numbers.

print("\nFilled With 0:")
print(sales["Sales"].fillna(0))
