import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Department": ["IT", "HR", "IT", "Finance"],
    "Salary": [50000, 45000, 60000, 55000]
}

df = pd.DataFrame(employees)

print("Original Data:")
print(df)

# --------------------------------------------------
# 1. Add a column with one value
# --------------------------------------------------

df["Country"] = "India"

print("\nCountry Column Added:")
print(df)

# --------------------------------------------------
# 2. Add a calculated column
# --------------------------------------------------

# Bonus is 10 percent of salary.

df["Bonus"] = df["Salary"] * 0.10

print("\nBonus Column Added:")
print(df)

# --------------------------------------------------
# 3. Drop one column
# --------------------------------------------------

# axis=1 drops a column.
# The result must be saved if we want to keep it.

without_country = df.drop("Country", axis=1)

print("\nCountry Column Dropped:")
print(without_country)

# --------------------------------------------------
# 4. Drop several columns
# --------------------------------------------------

print("\nCountry and Bonus Dropped:")
print(df.drop(["Country", "Bonus"], axis=1))

# --------------------------------------------------
# 5. Drop rows
# --------------------------------------------------

# axis=0 drops rows.
# Here 0 and 2 are row labels.

print("\nFirst and Third Rows Dropped:")
print(df.drop([0, 2], axis=0))
