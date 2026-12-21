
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
# 1. Display data types of all columns
# --------------------------------------------------

print("\nData Types:")
print(df.dtypes)

# EmployeeID    int64
# Name         object
# Department   object
# Salary        int64
# Experience    int64

# --------------------------------------------------
# 2. Display data type of individual columns
# --------------------------------------------------

print("\nEmployeeID Data Type:")
print(df["EmployeeID"].dtype)

print("\nName Data Type:")
print(df["Name"].dtype)

print("\nSalary Data Type:")
print(df["Salary"].dtype)

# --------------------------------------------------
# 3. Convert Salary from integer to float
# --------------------------------------------------

df["Salary"] = df["Salary"].astype(float)

print("\nData Types After Salary Conversion:")
print(df.dtypes)

# --------------------------------------------------
# 4. Convert Department into category
# --------------------------------------------------

df["Department"] = df["Department"].astype("category")

print("\nData Types After Department Conversion:")
print(df.dtypes)

# --------------------------------------------------
# 5. Display DataFrame
# --------------------------------------------------

print("\nUpdated DataFrame:")
print(df)
