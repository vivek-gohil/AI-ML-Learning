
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
# 1. Display DataFrame information
# --------------------------------------------------

print("\nDataFrame Information:")
df.info()

# info() displays:
# - Index range
# - Number of entries
# - Column names
# - Non-null count for each column
# - Data types
# - Memory usage

# --------------------------------------------------
# 2. Create a DataFrame with missing values
# --------------------------------------------------

employees_with_missing_values = {
    "EmployeeID": [101, 102, 103, 104],
    "Name": ["Amit", "Rahul", None, "Sneha"],
    "Department": ["IT", "HR", "IT", None],
    "Salary": [50000, 45000, 60000, None]
}

df_missing = pd.DataFrame(employees_with_missing_values)

print("\nDataFrame With Missing Values:")
print(df_missing)

# --------------------------------------------------
# 3. Inspect missing values using info()
# --------------------------------------------------

print("\nInformation About Missing DataFrame:")
df_missing.info()

# Compare non-null counts:
# Name has 3 non-null values.
# Department has 3 non-null values.
# Salary has 3 non-null values.

# --------------------------------------------------
# 4. Check memory usage
# --------------------------------------------------

print("\nMemory Usage:")
print(df.memory_usage())

# index=False excludes the row index from this report.
print("\nMemory Usage Without Index:")
print(df.memory_usage(index=False))
