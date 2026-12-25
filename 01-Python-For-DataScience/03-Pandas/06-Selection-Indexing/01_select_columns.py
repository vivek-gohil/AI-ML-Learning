import pandas as pd

# Create an employee dataset.
employees = {
    "EmployeeID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Select one column as a Series
# --------------------------------------------------

# df["Name"] returns one column.
# The result is a Series, not a DataFrame.

print("\nName Column as a Series:")
print(df["Name"])
print("Type:", type(df["Name"]))

# --------------------------------------------------
# 2. Select one column as a DataFrame
# --------------------------------------------------

# A list with one column name returns a DataFrame.
# Notice the double brackets.

print("\nName Column as a DataFrame:")
print(df[["Name"]])
print("Type:", type(df[["Name"]]))

# --------------------------------------------------
# 3. Select a column with dot notation
# --------------------------------------------------

# df.Department works when the column name is a simple word.
# It does not work well for names with spaces or special characters.
# df["Department"] is the safer habit.

print("\nDepartment Using Dot Notation:")
print(df.Department)

# --------------------------------------------------
# 4. Select a column and use a Series method
# --------------------------------------------------

print("\nHighest Salary:")
print(df["Salary"].max())

print("\nUnique Departments:")
print(df["Department"].unique())
