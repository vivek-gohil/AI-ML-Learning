import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "City": ["Mumbai", "Pune", "Mumbai", "Delhi", "Pune", "Delhi"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 70000]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Both conditions must be true
# --------------------------------------------------

# Use & for AND.
# Put each condition inside parentheses.

it_and_high_salary = (df["Department"] == "IT") & (df["Salary"] > 50000)

print("\nIT Employees With Salary Above 50000:")
print(df[it_and_high_salary])

# --------------------------------------------------
# 2. At least one condition must be true
# --------------------------------------------------

# Use | for OR.

hr_or_delhi = (df["Department"] == "HR") | (df["City"] == "Delhi")

print("\nHR Employees or Delhi Employees:")
print(df[hr_or_delhi])

# --------------------------------------------------
# 3. Three conditions
# --------------------------------------------------

selected = (
    (df["Department"] == "IT")
    & (df["City"] == "Mumbai")
    & (df["Salary"] >= 50000)
)

print("\nIT Employees in Mumbai With Salary 50000 or More:")
print(df[selected])

# --------------------------------------------------
# 4. Select columns after filtering
# --------------------------------------------------

print("\nNames and Salaries Only:")
print(df.loc[it_and_high_salary, ["Name", "Salary"]])
