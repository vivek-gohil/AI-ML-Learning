
import pandas as pd

# --------------------------------------------------
# 1. Create Employee DataFrame
# --------------------------------------------------

employees = {
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000],
    "Experience": [3, 2, 5, 4, 1]
}

df = pd.DataFrame(employees)

print("Original Employee DataFrame:")
print(df)


# --------------------------------------------------
# 2. shape - Number of rows and columns
# --------------------------------------------------

print("\nDataFrame Shape:")
print(df.shape)

# Output: (5, 5)

# First value = Number of rows
# Second value = Number of columns

print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])


# --------------------------------------------------
# 3. size - Total number of elements
# --------------------------------------------------

print("\nDataFrame Size:")
print(df.size)

# Output: 25
# 5 rows * 5 columns = 25 elements


# --------------------------------------------------
# 4. ndim - Number of dimensions
# --------------------------------------------------

print("\nDataFrame Dimensions:")
print(df.ndim)

# Output: 2
# DataFrame is a two-dimensional structure.


# --------------------------------------------------
# 5. index - Row index information
# --------------------------------------------------

print("\nDataFrame Index:")
print(df.index)

# Output: RangeIndex(start=0, stop=5, step=1)


# --------------------------------------------------
# 6. columns - Column names
# --------------------------------------------------

print("\nDataFrame Columns:")
print(df.columns)

# Display individual column names
for column in df.columns:
    print(column)


# --------------------------------------------------
# 7. dtypes - Data type of each column
# --------------------------------------------------

print("\nData Types:")
print(df.dtypes)

# EmployeeID     int64
# Name          object
# Department    object
# Salary         int64
# Experience     int64


# --------------------------------------------------
# 8. to_numpy() - Underlying data
# --------------------------------------------------

print("\nDataFrame Values:")
print(df.to_numpy())

# Returns the underlying data as a NumPy array.
# Useful when working with numerical libraries.


# --------------------------------------------------
# 9. axes - Row and column axes
# --------------------------------------------------

print("\nDataFrame Axes:")
print(df.axes)

# axes[0] = Row index
# axes[1] = Column labels

print("Row Axis:", df.axes[0])
print("Column Axis:", df.axes[1])


# --------------------------------------------------
# 10. T - Transpose DataFrame
# --------------------------------------------------

print("\nOriginal DataFrame:")
print(df)

print("\nTransposed DataFrame:")
print(df.T)

# Rows become columns and columns become rows.


# --------------------------------------------------
# 11. info() - DataFrame information
# --------------------------------------------------

print("\nDataFrame Information:")
df.info()

# Displays:
# - Number of rows
# - Number of columns
# - Column names
# - Non-null values
# - Data types
# - Memory usage


# --------------------------------------------------
# 12. describe() - Statistical summary
# --------------------------------------------------

print("\nStatistical Summary:")
print(df.describe())

# By default, describe() summarizes numeric columns.
# Includes:
# count, mean, std, min, 25%, 50%, 75%, max


# --------------------------------------------------
# 13. describe(include="all")
# --------------------------------------------------

print("\nComplete Statistical Summary:")
print(df.describe(include="all"))

# Includes both numerical and categorical columns.


# --------------------------------------------------
# 14. Custom Index
# --------------------------------------------------

print("\nDataFrame with Custom Index:")

df_custom = df.set_index("EmployeeID")

print(df_custom)

print("\nCustom Index:")
print(df_custom.index)
