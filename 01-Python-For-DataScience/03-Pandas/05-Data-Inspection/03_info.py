import pandas as pd

# Create an employee dataset with some missing values.
employees = {
    "EmployeeID": [101, 102, 103, 104, 105, 106],
    "Name": ["Amit", "Rahul", "Priya", None, "Karan", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", None, "IT"],
    "Salary": [50000, 45000, 60000, 55000, 40000, None],
    "JoiningDate": ["2021-01-10", "2022-03-15", "2020-07-01", "2023-11-20", "2024-02-05", "2021-09-12"]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Basic information with info()
# --------------------------------------------------

# info() gives a short report of the DataFrame.
# It shows:
# - number of rows
# - column names
# - non-null count
# - data type of each column
# - memory usage

print("\nDataFrame Information:")
df.info()

# --------------------------------------------------
# 2. Read the non-null count
# --------------------------------------------------

# Non-null means the value is present.
# If a column has fewer non-null values than total rows,
# that column has missing values.

print("\nRows in DataFrame:", len(df))
print("Non-null count in each column:")
print(df.count())

# --------------------------------------------------
# 3. Check data types
# --------------------------------------------------

# dtypes shows the data type of every column.
# object usually means text.
# int64 and float64 are numbers.
# Salary became float64 because it contains a missing value.

print("\nColumn Data Types:")
print(df.dtypes)

# --------------------------------------------------
# 4. Convert a text date column and inspect again
# --------------------------------------------------

# JoiningDate is stored as text right now.
# to_datetime() converts it into a real date type.

df["JoiningDate"] = pd.to_datetime(df["JoiningDate"])

print("\nInformation After Date Conversion:")
df.info()

# --------------------------------------------------
# 5. Check memory usage
# --------------------------------------------------

# memory_usage() shows how much memory each column uses.
# deep=True gives a more accurate size for text columns.

print("\nMemory Usage:")
print(df.memory_usage(deep=True))

# --------------------------------------------------
# 6. A simple inspection checklist
# --------------------------------------------------

print("\nInspection Checklist:")
print("Shape:", df.shape)
print("Columns:", list(df.columns))
print("Missing values:")
print(df.isna().sum())
