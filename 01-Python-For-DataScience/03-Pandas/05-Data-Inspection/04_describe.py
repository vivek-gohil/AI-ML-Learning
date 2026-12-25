import pandas as pd

# Create a student marks dataset.
students = {
    "StudentID": [1, 2, 3, 4, 5, 6, 7, 8],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha", "Raj", "Anjali"],
    "Class": ["A", "B", "A", "A", "B", "A", "B", "B"],
    "Math": [78, 85, 92, 66, 74, 88, 59, 81],
    "Science": [82, 79, 95, 70, 68, 90, 62, 84],
    "English": [74, 88, 85, 80, 72, 91, 65, 77]
}

df = pd.DataFrame(students)

print("Student Marks:")
print(df)

# --------------------------------------------------
# 1. Summary of numeric columns
# --------------------------------------------------

# describe() gives a quick statistical summary.
# By default, it includes only numeric columns.
# It shows count, mean, std, min, quartiles and max.

print("\nNumeric Summary:")
print(df.describe())

# --------------------------------------------------
# 2. Summary of text columns
# --------------------------------------------------

# include="str" summarizes text columns.
# unique is the number of different values.
# top is the most common value.
# freq is how many times the top value appears.

print("\nText Column Summary:")
print(df.describe(include="str"))

# --------------------------------------------------
# 3. Summary of all columns
# --------------------------------------------------

# include="all" includes both numbers and text.
# Some values will be NaN because they do not apply
# to every column type.

print("\nSummary of All Columns:")
print(df.describe(include="all"))

# --------------------------------------------------
# 4. Custom percentiles
# --------------------------------------------------

# percentiles lets us choose extra cutoff points.
# 0.25 means 25 percent of values are at or below that number.

print("\nCustom Percentiles for Marks:")
print(df[["Math", "Science", "English"]].describe(percentiles=[0.1, 0.5, 0.9]))

# --------------------------------------------------
# 5. Describe one column
# --------------------------------------------------

print("\nMath Summary:")
print(df["Math"].describe())

# --------------------------------------------------
# 6. Read the summary in simple words
# --------------------------------------------------

math_summary = df["Math"].describe()

print("\nSimple Reading of Math Summary:")
print("Students counted:", math_summary["count"])
print("Average marks:", math_summary["mean"])
print("Lowest marks:", math_summary["min"])
print("Highest marks:", math_summary["max"])

# --------------------------------------------------
# 7. Exclude columns we do not need
# --------------------------------------------------

# exclude="number" skips numeric columns.
# This is another way to see only text columns.

print("\nSummary Without Numeric Columns:")
print(df.describe(exclude="number"))
