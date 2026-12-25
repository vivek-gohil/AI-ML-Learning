
import pandas as pd
import json
from pathlib import Path

# --------------------------------------------------
# 1. Prepare sample JSON file
# --------------------------------------------------

# Create employee dataset.
employees = [
    {
        "EmployeeID": 101,
        "Name": "Amit",
        "Department": "IT",
        "Salary": 50000
    },
    {
        "EmployeeID": 102,
        "Name": "Rahul",
        "Department": "HR",
        "Salary": 45000
    },
    {
        "EmployeeID": 103,
        "Name": "Priya",
        "Department": "IT",
        "Salary": 60000
    },
    {
        "EmployeeID": 104,
        "Name": "Sneha",
        "Department": "Finance",
        "Salary": 55000
    }
]

# Create a data folder if it does not exist.
Path("data").mkdir(exist_ok=True)

# Save employee data into a JSON file.
with open("data/employees.json", "w") as file:

    json.dump(employees, file, indent=4)

# --------------------------------------------------
# 2. Read JSON file
# --------------------------------------------------

# read_json() reads JSON data and converts it
# into a Pandas DataFrame.

df = pd.read_json("data/employees.json")

print("Employee Data:")
print(df)

# --------------------------------------------------
# 3. Read JSON with records orientation
# --------------------------------------------------

# orient specifies the JSON data structure.
# records means each employee is represented
# as a separate JSON object.

df = pd.read_json(
    "data/employees.json",
    orient="records"
)

print("\nJSON Using Records Orientation:")
print(df)

# --------------------------------------------------
# 4. Select specific columns
# --------------------------------------------------

# After reading JSON, we can use normal
# DataFrame operations to select columns.

df = pd.read_json("data/employees.json")

df = df[["EmployeeID", "Name", "Salary"]]

print("\nSelected Employee Columns:")
print(df)

# --------------------------------------------------
# 5. Read JSON Lines file
# --------------------------------------------------

# JSON Lines stores one JSON object per line.
# Each line represents one employee record.

json_lines = [
    {"EmployeeID": 101, "Name": "Amit", "Salary": 50000},
    {"EmployeeID": 102, "Name": "Rahul", "Salary": 45000},
    {"EmployeeID": 103, "Name": "Priya", "Salary": 60000}
]

with open("data/employees.jsonl", "w") as file:

    for employee in json_lines:
        file.write(json.dumps(employee) + "\n")

# lines=True tells Pandas that each line
# contains a separate JSON record.

df = pd.read_json(
    "data/employees.jsonl",
    lines=True
)

print("\nJSON Lines Data:")
print(df)

# --------------------------------------------------
# 6. Save DataFrame into JSON format
# --------------------------------------------------

# to_json() converts a DataFrame into JSON format.
# orient="records" stores each row as a JSON object.

df.to_json(
    "data/employees_output.json",
    orient="records",
    indent=4
)

print("\nJSON file created successfully.")
