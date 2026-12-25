
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Prepare sample CSV file
# --------------------------------------------------

# Create a sample employee dataset.
employees = {
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000],
    "Experience": [3, 2, 5, 4, 1]
}

df = pd.DataFrame(employees)

# Create a data folder if it does not exist.
Path("data").mkdir(exist_ok=True)

# Save the DataFrame into a CSV file.
df.to_csv("data/employees.csv", index=False)

# --------------------------------------------------
# 2. Read complete CSV file
# --------------------------------------------------

# read_csv() reads data from a CSV file
# and converts it into a Pandas DataFrame.

df = pd.read_csv("data/employees.csv")

print("Complete Employee Data:")
print(df)

# --------------------------------------------------
# 3. Read only a specific number of rows
# --------------------------------------------------

# nrows specifies how many rows should be read.

df = pd.read_csv("data/employees.csv", nrows=3)

print("\nFirst 3 Employees:")
print(df)

# --------------------------------------------------
# 4. Read selected columns
# --------------------------------------------------

# usecols allows us to read only the required columns.
# This is useful when a CSV file contains many columns.

df = pd.read_csv(
    "data/employees.csv",
    usecols=["EmployeeID", "Name", "Salary"]
)

print("\nSelected Columns:")
print(df)

# --------------------------------------------------
# 5. Set a column as the DataFrame index
# --------------------------------------------------

# index_col specifies which column should be used
# as the row index.

df = pd.read_csv(
    "data/employees.csv",
    index_col="EmployeeID"
)

print("\nEmployeeID as Index:")
print(df)

# --------------------------------------------------
# 6. Read CSV without using the first row as header
# --------------------------------------------------

# header=None tells Pandas that the CSV file
# does not contain column names.

df = pd.read_csv(
    "data/employees.csv",
    header=None
)

print("\nCSV Without Header:")
print(df)

# --------------------------------------------------
# 7. Skip rows while reading CSV
# --------------------------------------------------

# skiprows skips the specified rows from the file.
# Here, the first row (header) is skipped.

df = pd.read_csv(
    "data/employees.csv",
    skiprows=1,
    header=None
)

print("\nCSV After Skipping First Row:")
print(df)
