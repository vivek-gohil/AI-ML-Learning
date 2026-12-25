import pandas as pd

# Create an employee dataset.
employees = {
    "EmployeeID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha", "Raj", "Anjali"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance", "Sales"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 70000, 65000, 48000],
    "Experience": [3, 2, 5, 4, 1, 6, 7, 2]
}

df = pd.DataFrame(employees)

print("Complete Employee Data:")
print(df)

# --------------------------------------------------
# 1. View the first rows with head()
# --------------------------------------------------

# head() shows the first rows of a DataFrame.
# By default, it shows 5 rows.
# This is useful when the data is very large.

print("\nFirst 5 Rows:")
print(df.head())

# --------------------------------------------------
# 2. View a custom number of first rows
# --------------------------------------------------

# Pass a number to head() to control how many rows are shown.

print("\nFirst 3 Rows:")
print(df.head(3))

# --------------------------------------------------
# 3. View the last rows with tail()
# --------------------------------------------------

# tail() shows the last rows of a DataFrame.
# By default, it shows 5 rows.

print("\nLast 5 Rows:")
print(df.tail())

# --------------------------------------------------
# 4. View a custom number of last rows
# --------------------------------------------------

print("\nLast 2 Rows:")
print(df.tail(2))

# --------------------------------------------------
# 5. Use head() and tail() on one column
# --------------------------------------------------

# A single column is a Series.
# head() and tail() also work on a Series.

print("\nFirst 3 Salaries:")
print(df["Salary"].head(3))

print("\nLast 3 Names:")
print(df["Name"].tail(3))

# --------------------------------------------------
# 6. Quick check before deeper analysis
# --------------------------------------------------

# A common first check is:
# - look at the first few rows
# - look at the last few rows
# - confirm the data loaded correctly

print("\nQuick Start Check:")
print("Rows and columns:", df.shape)
print("\nTop rows:")
print(df.head(2))
print("\nBottom rows:")
print(df.tail(2))
