import pandas as pd

# Create an employee dataset with missing values.
# None becomes a missing value in Pandas.
employees = {
    "Name": ["Amit", "Rahul", None, "Sneha", "Karan"],
    "Department": ["IT", None, "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, None, 40000],
    "Experience": [3, 2, None, 4, 1]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Find missing values
# --------------------------------------------------

# isna() returns True where a value is missing.

print("\nMissing Value Mask:")
print(df.isna())

# --------------------------------------------------
# 2. Count missing values in each column
# --------------------------------------------------

print("\nMissing Count by Column:")
print(df.isna().sum())

# --------------------------------------------------
# 3. Count missing values in each row
# --------------------------------------------------

print("\nMissing Count by Row:")
print(df.isna().sum(axis=1))

# --------------------------------------------------
# 4. Check whether any value is missing
# --------------------------------------------------

print("\nDoes any column have a missing value?")
print(df.isna().any())

print("\nTotal Missing Values:")
print(df.isna().sum().sum())

# --------------------------------------------------
# 5. Find rows that contain a missing value
# --------------------------------------------------

rows_with_missing = df.isna().any(axis=1)

print("\nRows With Missing Values:")
print(df[rows_with_missing])
