import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 45000, 60000, 55000, 40000]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. transform() keeps the original row count
# --------------------------------------------------

# agg() returns one row for each group.
# transform() returns one value for each original row.

df["DepartmentAverage"] = df.groupby("Department")["Salary"].transform("mean")

print("\nDepartment Average Added to Every Row:")
print(df)

# --------------------------------------------------
# 2. Compare each row with its group
# --------------------------------------------------

df["DifferenceFromAverage"] = df["Salary"] - df["DepartmentAverage"]

print("\nDifference From Department Average:")
print(df)

# --------------------------------------------------
# 3. Mark salaries above the department average
# --------------------------------------------------

df["AboveAverage"] = df["Salary"] > df["DepartmentAverage"]

print("\nAbove Department Average:")
print(df[["Name", "Department", "Salary", "AboveAverage"]])

# --------------------------------------------------
# 4. Fill missing values with the group average
# --------------------------------------------------

scores = pd.DataFrame({
    "Department": ["IT", "IT", "HR", "HR"],
    "Score": [80, None, 70, None]
})

scores["ScoreFilled"] = scores.groupby("Department")["Score"].transform(
    lambda values: values.fillna(values.mean())
)

print("\nMissing Scores Filled With Group Average:")
print(scores)
