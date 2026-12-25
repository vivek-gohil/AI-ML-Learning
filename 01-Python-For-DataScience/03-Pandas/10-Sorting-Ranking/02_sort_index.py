import pandas as pd

# Create an employee dataset with employee ID as the index.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Salary": [50000, 45000, 60000, 55000]
}

df = pd.DataFrame(employees, index=[103, 101, 104, 102])
df.index.name = "EmployeeID"

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Sort the index from small to large
# --------------------------------------------------

print("\nIndex Sorted Ascending:")
print(df.sort_index())

# --------------------------------------------------
# 2. Sort the index from large to small
# --------------------------------------------------

print("\nIndex Sorted Descending:")
print(df.sort_index(ascending=False))

# --------------------------------------------------
# 3. Sort column names
# --------------------------------------------------

# axis=1 sorts the columns by their names.

print("\nColumns Sorted by Name:")
print(df.sort_index(axis=1))

# --------------------------------------------------
# 4. Sort one level of a two-level index
# --------------------------------------------------

sales = pd.DataFrame(
    {"Amount": [25000, 4000, 18000, 900]},
    index=pd.MultiIndex.from_tuples(
        [("West", "Mumbai"), ("East", "Delhi"), ("West", "Pune"), ("East", "Kolkata")],
        names=["Region", "City"]
    )
)

print("\nSales With Two Index Levels:")
print(sales)

print("\nSorted by City Level:")
print(sales.sort_index(level="City"))
