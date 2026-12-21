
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
# 1. values - Get underlying data
# --------------------------------------------------

print("\nDataFrame Values:")
print(df.values)

# values returns the underlying data as an array.
# Since this DataFrame contains mixed data types,
# the returned array will generally have object dtype.

# Access individual values using array positions
print("\nFirst Employee Record:")
print(df.values[0])

# Access the first employee's salary.
# Salary is at row position 0 and column position 3.
print("\nFirst Employee Salary:")
print(df.values[0][3])

# --------------------------------------------------
# 2. axes - Get row and column axes
# --------------------------------------------------

print("\nDataFrame Axes:")
print(df.axes)

# axes[0] represents row labels.
# axes[1] represents column labels.

print("\nRow Axis:")
print(df.axes[0])

print("\nColumn Axis:")
print(df.axes[1])

# --------------------------------------------------
# 3. Access individual axis information
# --------------------------------------------------

print("\nNumber of Row Labels:")
print(len(df.axes[0]))

print("\nNumber of Column Labels:")
print(len(df.axes[1]))
