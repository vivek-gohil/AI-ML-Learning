import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, None],
    "Experience": [3, 5, 5, 4, 2]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Sort by one column
# --------------------------------------------------

# sort_values() returns a new DataFrame.
# The default order is smallest to largest.

print("\nSorted by Salary:")
print(df.sort_values("Salary"))

# --------------------------------------------------
# 2. Sort from largest to smallest
# --------------------------------------------------

print("\nSorted by Salary, High to Low:")
print(df.sort_values("Salary", ascending=False))

# --------------------------------------------------
# 3. Sort by two columns
# --------------------------------------------------

# Department is sorted A to Z.
# Inside each department, experience is sorted high to low.

print("\nSorted by Department, Then Experience:")
print(df.sort_values(
    ["Department", "Experience"],
    ascending=[True, False]
))

# --------------------------------------------------
# 4. Choose where missing values go
# --------------------------------------------------

# na_position="first" puts missing values at the top.

print("\nMissing Salary at the Top:")
print(df.sort_values("Salary", na_position="first"))

# --------------------------------------------------
# 5. Sort and reset the row numbers
# --------------------------------------------------

sorted_df = df.sort_values("Name").reset_index(drop=True)

print("\nSorted by Name With a Fresh Index:")
print(sorted_df)
