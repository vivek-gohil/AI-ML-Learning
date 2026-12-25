import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "Sales"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 48000],
    "Experience": [3, 2, 5, 4, 1, 6]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. AND operator
# --------------------------------------------------

# & means both conditions must be true.
# Do not use the Python word "and" between Series.

print("\nIT and Experience Above 3:")
print(df[(df["Department"] == "IT") & (df["Experience"] > 3)])

# --------------------------------------------------
# 2. OR operator
# --------------------------------------------------

# | means either condition can be true.
# Do not use the Python word "or" between Series.

print("\nHR or Sales:")
print(df[(df["Department"] == "HR") | (df["Department"] == "Sales")])

# --------------------------------------------------
# 3. NOT operator
# --------------------------------------------------

# ~ reverses True and False.
# It keeps the rows that do not match the condition.

print("\nEmployees Who Are Not in IT:")
print(df[~(df["Department"] == "IT")])

# --------------------------------------------------
# 4. Combine AND, OR and NOT
# --------------------------------------------------

# Parentheses control the order.
# This keeps employees who are not in HR
# and who have either high salary or high experience.

selected = (
    ~(df["Department"] == "HR")
    & ((df["Salary"] >= 55000) | (df["Experience"] >= 5))
)

print("\nSelected Employees:")
print(df[selected])
