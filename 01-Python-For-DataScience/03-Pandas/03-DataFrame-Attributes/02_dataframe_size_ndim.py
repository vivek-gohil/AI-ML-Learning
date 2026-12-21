
import pandas as pd

# Create Employee dataset
employees = {
    "EmployeeID": [101, 102, 103, 104, 105, 106, 107],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha", "Raj"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 70000, 65000],
    "Experience": [3, 2, 5, 4, 1, 6, 7]
}

# Create DataFrame
df = pd.DataFrame(employees)

print("Employee DataFrame:")
print(df)

# --------------------------------------------------
# 1. size - Total number of elements
# --------------------------------------------------

# size returns the total number of cells in DataFrame.
# Formula: Number of rows * Number of columns

print("\nDataFrame Size:")
print(df.size)

# 7 rows * 5 columns = 35 elements

# --------------------------------------------------
# 2. ndim - Number of dimensions
# --------------------------------------------------

# ndim returns the number of dimensions.
# A DataFrame is a two-dimensional structure.

print("\nDataFrame Dimensions:")
print(df.ndim)

# Output: 2

# --------------------------------------------------
# 3. Compare shape and size
# --------------------------------------------------

print("\nShape:", df.shape)
print("Size:", df.size)
print("Dimensions:", df.ndim)
