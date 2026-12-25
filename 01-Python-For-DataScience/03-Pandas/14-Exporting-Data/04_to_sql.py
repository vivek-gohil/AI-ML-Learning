import sqlite3
from pathlib import Path

import pandas as pd

# Save the sample database in the Pandas data folder.
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(exist_ok=True)

# Create an employee dataset.
employees = pd.DataFrame({
    "EmployeeID": [101, 102, 103, 104],
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Department": ["IT", "HR", "IT", "Finance"],
    "Salary": [50000, 45000, 60000, 55000]
})

print("Employee Data:")
print(employees)

# --------------------------------------------------
# 1. Connect to a SQLite database
# --------------------------------------------------

# sqlite3 creates the database file if it does not exist.

db_path = DATA_DIR / "employees_export.db"
connection = sqlite3.connect(db_path)

# --------------------------------------------------
# 2. Export the DataFrame to a table
# --------------------------------------------------

# if_exists="replace" replaces the table when we run the file again.
# index=False keeps the row numbers out of the table.

employees.to_sql(
    "employees",
    connection,
    if_exists="replace",
    index=False
)

print("\nDatabase Saved At:")
print(db_path)

# --------------------------------------------------
# 3. Read the table back
# --------------------------------------------------

loaded = pd.read_sql("SELECT * FROM employees", connection)

print("\nData Read Back From SQLite:")
print(loaded)

# --------------------------------------------------
# 4. Read a filtered query
# --------------------------------------------------

it_employees = pd.read_sql(
    "SELECT Name, Salary FROM employees WHERE Department = 'IT'",
    connection
)

print("\nIT Employees From SQL:")
print(it_employees)

connection.close()
