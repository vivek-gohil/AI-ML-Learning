import pandas as pd
from pathlib import Path

# Save sample files in the Pandas data folder.
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(exist_ok=True)

# Create an employee dataset.
employees = pd.DataFrame({
    "EmployeeID": [101, 102, 103],
    "Name": ["Amit", "Rahul", "Priya"],
    "Department": ["IT", "HR", "IT"],
    "Salary": [50000, 45000, 60000]
})

print("Employee Data:")
print(employees)

# --------------------------------------------------
# 1. Export JSON as a list of records
# --------------------------------------------------

# orient="records" writes one object for each row.
# This format is easy to read.

records_path = DATA_DIR / "employees_records.json"
employees.to_json(records_path, orient="records", indent=2)

print("\nRecords JSON Saved At:")
print(records_path)

# --------------------------------------------------
# 2. Export JSON as columns
# --------------------------------------------------

columns_path = DATA_DIR / "employees_columns.json"
employees.to_json(columns_path, orient="columns", indent=2)

print("\nColumns JSON Saved At:")
print(columns_path)

# --------------------------------------------------
# 3. Read the records file back
# --------------------------------------------------

loaded = pd.read_json(records_path)

print("\nData Read Back From JSON:")
print(loaded)
