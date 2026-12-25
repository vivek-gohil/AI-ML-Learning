
import pandas as pd
import sqlite3
from pathlib import Path

# --------------------------------------------------
# 1. Create SQLite database connection
# --------------------------------------------------

# sqlite3.connect() establishes a connection
# with an SQLite database.

# If the database does not exist, SQLite creates it.

Path("data").mkdir(exist_ok=True)

connection = sqlite3.connect("data/employees.db")

# --------------------------------------------------
# 2. Prepare employee dataset
# --------------------------------------------------

employees = {
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000],
    "Experience": [3, 2, 5, 4, 1]
}

df = pd.DataFrame(employees)

# --------------------------------------------------
# 3. Store DataFrame in SQLite database
# --------------------------------------------------

# to_sql() stores DataFrame data in a database table.
#
# if_exists="replace" replaces the existing table
# if it already exists.
#
# index=False prevents the DataFrame index
# from being stored as a database column.

df.to_sql(
    "employees",
    connection,
    if_exists="replace",
    index=False
)

print("Employee table created successfully.")

# --------------------------------------------------
# 4. Read complete table using read_sql()
# --------------------------------------------------

# read_sql() executes a SQL query or reads a table
# and returns the result as a DataFrame.

df = pd.read_sql(
    "SELECT * FROM employees",
    connection
)

print("\nComplete Employee Data:")
print(df)

# --------------------------------------------------
# 5. Read selected columns
# --------------------------------------------------

# SQL SELECT retrieves only the required columns.

df = pd.read_sql(
    "SELECT EmployeeID, Name, Salary FROM employees",
    connection
)

print("\nSelected Employee Columns:")
print(df)

# --------------------------------------------------
# 6. Read data using WHERE condition
# --------------------------------------------------

# WHERE filters records based on a condition.
# Here, only employees from the IT department
# are retrieved.

df = pd.read_sql(
    "SELECT * FROM employees WHERE Department = 'IT'",
    connection
)

print("\nIT Department Employees:")
print(df)

# --------------------------------------------------
# 7. Read data using ORDER BY
# --------------------------------------------------

# ORDER BY sorts records based on a column.
# DESC means descending order.

df = pd.read_sql(
    "SELECT * FROM employees ORDER BY Salary DESC",
    connection
)

print("\nEmployees Sorted by Salary:")
print(df)

# --------------------------------------------------
# 8. Use read_sql_query()
# --------------------------------------------------

# read_sql_query() specifically executes SQL queries.
# It is useful when we want to execute SELECT queries.

df = pd.read_sql_query(
    "SELECT * FROM employees WHERE Salary > 45000",
    connection
)

print("\nEmployees With Salary Greater Than 45000:")
print(df)

# --------------------------------------------------
# 9. Close database connection
# --------------------------------------------------

# close() releases the database connection.
# It is a good practice to close connections
# after completing database operations.

connection.close()

print("\nDatabase Connection Closed.")
