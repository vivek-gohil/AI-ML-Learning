import pandas as pd

# Create sales for two months.
# The columns are the same, so the tables can be stacked.
january = pd.DataFrame({
    "OrderID": [1, 2],
    "City": ["Mumbai", "Delhi"],
    "Amount": [25000, 4000]
})

february = pd.DataFrame({
    "OrderID": [3, 4],
    "City": ["Pune", "Mumbai"],
    "Amount": [18000, 9000]
})

print("January Sales:")
print(january)

print("\nFebruary Sales:")
print(february)

# --------------------------------------------------
# 1. Stack rows
# --------------------------------------------------

# axis=0 stacks tables one below the other.
# This is the default.

print("\nSales Stacked by Row:")
print(pd.concat([january, february]))

# --------------------------------------------------
# 2. Reset the index while stacking
# --------------------------------------------------

# ignore_index=True creates a fresh index.

print("\nStacked Sales With a Fresh Index:")
print(pd.concat([january, february], ignore_index=True))

# --------------------------------------------------
# 3. Add a label to show the source table
# --------------------------------------------------

sales = pd.concat(
    [january, february],
    keys=["January", "February"]
)

print("\nStacked Sales With Month Labels:")
print(sales)

# --------------------------------------------------
# 4. Place tables side by side
# --------------------------------------------------

# axis=1 joins by the index position.

targets = pd.DataFrame({
    "Target": [30000, 5000]
})

print("\nJanuary Sales Beside Targets:")
print(pd.concat([january, targets], axis=1))
