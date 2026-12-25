import pandas as pd

# Create a dataset with missing values.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Department": ["IT", None, "IT", None],
    "Salary": [50000, None, 60000, 55000],
    "Experience": [3, 2, None, 4]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Fill missing numbers with one value
# --------------------------------------------------

# Fill only the numeric columns.
# A text column should not be filled with 0.

print("\nFill Missing Numbers With 0:")
print(df.fillna({"Salary": 0, "Experience": 0}))

# --------------------------------------------------
# 2. Fill each column with a different value
# --------------------------------------------------

# A dictionary lets us choose a fill value for each column.

filled = df.fillna({
    "Department": "Unknown",
    "Salary": 0,
    "Experience": 0
})

print("\nFill Each Column Differently:")
print(filled)

# --------------------------------------------------
# 3. Fill with the column average
# --------------------------------------------------

# mean() skips missing values.
# This is useful for numeric columns.

average_salary = df["Salary"].mean()
df["Salary"] = df["Salary"].fillna(average_salary)

print("\nSalary Filled With Average:")
print(df)

# --------------------------------------------------
# 4. Fill forward and backward
# --------------------------------------------------

scores = pd.DataFrame({
    "Day": [1, 2, 3, 4, 5],
    "Score": [70, None, None, 85, None]
})

print("\nOriginal Scores:")
print(scores)

# ffill() copies the last present value downward.
print("\nForward Fill:")
print(scores["Score"].ffill())

# bfill() copies the next present value upward.
print("\nBackward Fill:")
print(scores["Score"].bfill())
