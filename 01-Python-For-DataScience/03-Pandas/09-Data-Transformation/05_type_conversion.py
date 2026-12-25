import pandas as pd

# Create data where some types are not ready for calculation.
records = {
    "EmployeeID": [101, 102, 103, 104],
    "Salary": ["50000", "45000", "unknown", "55000"],
    "JoiningDate": ["2023-01-10", "2023-05-15", "2024-02-01", "2022-11-20"],
    "Active": ["True", "False", "True", "False"]
}

df = pd.DataFrame(records)

print("Original Data:")
print(df)
print("\nOriginal Types:")
print(df.dtypes)

# --------------------------------------------------
# 1. Convert a number column to text
# --------------------------------------------------

df["EmployeeID"] = df["EmployeeID"].astype(str)

print("\nEmployeeID as Text:")
print(df["EmployeeID"])

# --------------------------------------------------
# 2. Convert text numbers to numbers
# --------------------------------------------------

# errors="coerce" turns invalid text into a missing value.
# This avoids a crash when one value is not a number.

df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

print("\nSalary as Number:")
print(df["Salary"])

# --------------------------------------------------
# 3. Convert text dates to dates
# --------------------------------------------------

df["JoiningDate"] = pd.to_datetime(df["JoiningDate"])

print("\nJoiningDate as Date:")
print(df["JoiningDate"])

# --------------------------------------------------
# 4. Convert text true or false values
# --------------------------------------------------

df["Active"] = df["Active"].map({"True": True, "False": False})

print("\nActive as Boolean:")
print(df["Active"])

# --------------------------------------------------
# 5. Check the types again
# --------------------------------------------------

print("\nUpdated Types:")
print(df.dtypes)

print("\nAverage Salary, Missing Value Skipped:")
print(df["Salary"].mean())
