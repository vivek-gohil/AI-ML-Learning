
import numpy as np

# Create a 1D araray containing 10 employee salaries using numpy
salaries = np.array([50000, 60000, 55000, 70000, 65000, 72000, 58000, 62000, 75000, 80000])


# Create a 2D array containing marks of 4 students in 3 subjects using numpy
marks = np.array([
    [85, 90, 78],
    [88, 92, 80],
    [75, 85, 70],
    [90, 95, 88]
])

# Create a 3D array containing data for 2 classes, with 3 students each, and their scores in 2 subjects per student using numpy
scores = np.array([
    [
        [85, 90],  # Student 1 scores in 2 subjects
        [78, 82],  # Student 2 scores in 2 subjects
        [88, 91],  # Student 3 scores in 2 subjects
    ],
    [
        [92, 95],  # Student 1 scores in 2 subjects
        [80, 85],  # Student 2 scores in 2 subjects
        [89, 90],  # Student 3 scores in 2 subjects
    ]
])


# Display all three arrays and their dimensions
print("----- 1D ARRAY (Salaries) -----")
print(salaries)
print("Dimensions:", salaries.ndim)

print("\n----- 2D ARRAY (Marks) -----")
print(marks)
print("Dimensions:", marks.ndim)

print("\n----- 3D ARRAY (Scores) -----")
print(scores)
print("Dimensions:", scores.ndim)

