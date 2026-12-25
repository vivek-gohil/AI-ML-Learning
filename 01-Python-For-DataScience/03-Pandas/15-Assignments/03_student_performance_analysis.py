import pandas as pd

# Practice file.
# Write your own solution under each task.
# Do not change the starter data.

# Scenario:
# A class teacher wants to inspect student marks.
# One science mark was not entered.

students = pd.DataFrame({
    "StudentID": [1, 2, 3, 4, 5, 6],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Class": ["A", "A", "B", "B", "A", "B"],
    "Math": [78, 85, 92, 66, 74, 88],
    "Science": [82, 79, None, 70, 68, 90],
    "English": [74, 88, 85, 80, 72, 91]
})

print("Starter Data:")
print(students)

# --------------------------------------------------
# Tasks
# --------------------------------------------------
# 1. Show data types and missing-value counts.
# 2. Fill the missing Science mark using interpolate().
# 3. Add a Total column for Math, Science and English.
# 4. Add an Average column.
# 5. Show students whose average is 80 or more.
# 6. Show the highest Math score in each class.
# 7. Rank students by total marks. Use dense rank from high to low.
# 8. Sort the result by class, then by total marks from high to low.

# Task 1
# TODO: Print data types and missing-value counts.

# Task 2
# TODO: Interpolate the missing Science mark and print the result.

# Task 3
# TODO: Add Total and print the result.

# Task 4
# TODO: Add Average and print the result.

# Task 5
# TODO: Print students with average 80 or more.

# Task 6
# TODO: Print the highest Math score in each class.

# Task 7
# TODO: Add a dense rank and print the result.

# Task 8
# TODO: Sort by class and total marks, then print the result.
