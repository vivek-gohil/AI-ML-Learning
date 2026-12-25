import pandas as pd

# Create a course enrollment dataset.
enrollments = {
    "Student": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha", "Amit", "Rahul"],
    "Course": ["Python", "SQL", "Python", "Excel", "SQL", "Python", "SQL", None],
    "Batch": ["Morning", "Evening", "Morning", "Morning", "Evening", "Evening", "Morning", "Evening"],
    "Score": [78, 85, 92, 78, 85, 88, 90, 76]
}

df = pd.DataFrame(enrollments)

print("Enrollment Data:")
print(df)

# --------------------------------------------------
# 1. Find unique values with unique()
# --------------------------------------------------

# unique() returns the different values in a column.
# It keeps the order in which values first appear.
# Repeated values are shown only once.

print("\nUnique Courses:")
print(df["Course"].unique())

print("\nUnique Batches:")
print(df["Batch"].unique())

# --------------------------------------------------
# 2. Count unique values with nunique()
# --------------------------------------------------

# nunique() returns only the count of different values.
# By default, it does not count missing values.

print("\nNumber of Unique Courses:")
print(df["Course"].nunique())

print("\nNumber of Unique Students:")
print(df["Student"].nunique())

# --------------------------------------------------
# 3. Include missing values in the unique count
# --------------------------------------------------

# dropna=False counts a missing value as one unique value.

print("\nUnique Courses Including Missing Value:")
print(df["Course"].nunique(dropna=False))

# --------------------------------------------------
# 4. Unique counts for every column
# --------------------------------------------------

# DataFrame.nunique() applies the count to each column.

print("\nUnique Count for Every Column:")
print(df.nunique())

# --------------------------------------------------
# 5. unique() and nunique() are not the same
# --------------------------------------------------

# unique() shows the actual values.
# nunique() shows how many different values exist.

print("\nUnique Scores:")
print(df["Score"].unique())

print("\nNumber of Unique Scores:")
print(df["Score"].nunique())

# --------------------------------------------------
# 6. Check whether a column has repeated values
# --------------------------------------------------

# If nunique() is smaller than the number of rows,
# some values are repeated.

print("\nRows:", len(df))
print("Unique students:", df["Student"].nunique())
print("Student names are repeated:", df["Student"].nunique() < len(df))

# --------------------------------------------------
# 7. A simple inspection use
# --------------------------------------------------

print("\nQuick Category Check:")
print("Courses offered:", df["Course"].dropna().unique().tolist())
print("Number of batches:", df["Batch"].nunique())
