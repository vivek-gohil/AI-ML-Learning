import pandas as pd
from pathlib import Path

# Save sample files in the Pandas data folder.
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(exist_ok=True)

# Create an employee dataset.
employees = {
    "EmployeeID": [101, 102, 103, 104],
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Department": ["IT", "HR", "IT", "Finance"],
    "Salary": [50000, 45000, 60000, 55000]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Export to a CSV file
# --------------------------------------------------

# index=False keeps the row numbers out of the file.
csv_path = DATA_DIR / "employees_export.csv"
df.to_csv(csv_path, index=False)

print("\nCSV File Saved At:")
print(csv_path)

# --------------------------------------------------
# 2. Read the CSV file back
# --------------------------------------------------

loaded = pd.read_csv(csv_path)

print("\nData Read Back From CSV:")
print(loaded)

# --------------------------------------------------
# 3. Export selected columns
# --------------------------------------------------

selected_path = DATA_DIR / "employee_names.csv"
df[["EmployeeID", "Name"]].to_csv(selected_path, index=False)

print("\nSelected Columns Saved At:")
print(selected_path)
print(pd.read_csv(selected_path))
