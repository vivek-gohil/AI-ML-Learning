# Project requirements
# You are developing a Student Performance Analysis application for a college.

# The college wants to analyse student marks across five subjects:
# - Mathematics
# - Physics
# - Chemistry
# - English
# - Computer Science
# The application should generate student results, calculate averages, identify toppers and find students who need improvement.


import numpy as np

# ==========================================
# STUDENT PERFORMANCE ANALYSIS
# ==========================================

# 1. Student Information
student_ids = np.array([101, 102, 103, 104, 105, 106, 107, 108, 109, 110])

student_names = np.array(
    [
        "Amit",
        "Priya",
        "Rahul",
        "Sneha",
        "Vijay",
        "Neha",
        "Karan",
        "Pooja",
        "Rohit",
        "Anjali",
    ]
)

# Columns: Maths, Physics, Chemistry, English, Computer Science
marks = np.array(
    [
        [85, 78, 90, 88, 95],
        [65, 70, 68, 75, 80],
        [92, 95, 91, 89, 98],
        [45, 55, 50, 60, 65],
        [72, 75, 70, 68, 74],
        [88, 82, 85, 90, 92],
        [35, 40, 38, 45, 50],
        [95, 92, 96, 94, 99],
        [58, 62, 55, 65, 60],
        [80, 85, 82, 78, 88],
    ]
)

subjects = np.array(["Maths", "Physics", "Chemistry", "English", "Computer Science"])


# 2. Display Student Dataset
print("\n1. STUDENT DATASET")
print("-" * 60)

print("Student IDs:", student_ids)
print("Student Names:", student_names)
print("Marks:\n", marks)


# 3. Calculate Total Marks
print("\n2. TOTAL MARKS")
print("-" * 60)

total_marks = np.sum(marks, axis=1)

print("Total Marks:", total_marks)

# 4. Calculate Percentage and Grade
print("\n3. STUDENT PERCENTAGE AND GRADE")
print("-" * 60)

# Each subject is marked out of 100.
maximum_marks = marks.shape[1] * 100
percentages = total_marks / maximum_marks * 100

grades = np.select(
    [percentages >= 90, percentages >= 80, percentages >= 70,
     percentages >= 60, percentages >= 50],
    ["A+", "A", "B", "C", "D"],
    default="F",
)

for i in range(len(student_ids)):
    print(student_ids[i], student_names[i],
          "Percentage:", round(percentages[i], 2), "%", "Grade:", grades[i])


# 4. Calculate Average Marks
print("\n3. STUDENT-WISE AVERAGE")
print("-" * 60)

average_marks = np.mean(marks, axis=1)

print("Average Marks:", np.round(average_marks, 2))


# 5. Calculate Subject-wise Average
print("\n4. SUBJECT-WISE AVERAGE")
print("-" * 60)

subject_averages = np.mean(marks, axis=0)

for i in range(len(subjects)):
    print(subjects[i], ":", round(subject_averages[i], 2))

highest_average_index = np.argmax(subject_averages)
print("Highest class average:", subjects[highest_average_index],
      "(", round(subject_averages[highest_average_index], 2), ")")


# 6. Identify Highest and Lowest Marks
print("\n5. SUBJECT-WISE HIGHEST AND LOWEST MARKS")
print("-" * 60)

highest_marks = np.max(marks, axis=0)
lowest_marks = np.min(marks, axis=0)

for i in range(len(subjects)):
    print(subjects[i], "Highest:", highest_marks[i], "Lowest:", lowest_marks[i])


# 7. Calculate Pass or Fail
print("\n6. STUDENT RESULT")
print("-" * 60)

# A student passes only if every subject mark is >= 35
passed_students = np.all(marks >= 35, axis=1)

for i in range(len(student_ids)):
    result = "PASS" if passed_students[i] else "FAIL"
    print(student_ids[i], student_names[i], result)

failed_subject_students = np.any(marks < 35, axis=1)
print("\nStudents who failed at least one subject:")
for i in np.where(failed_subject_students)[0]:
    print(student_ids[i], student_names[i])


# 8. Identify Students with Average >= 75
print("\n7. STUDENTS WITH AVERAGE >= 75")
print("-" * 60)

high_performers = average_marks >= 75

print("Student IDs:", student_ids[high_performers])
print("Student Names:", student_names[high_performers])
print("Average Marks:", average_marks[high_performers])


# 9. Identify Topper
print("\n8. CLASS TOPPER")
print("-" * 60)

topper_index = np.argmax(average_marks)
ranking_indexes = np.argsort(average_marks)[::-1]

print("Topper ID:", student_ids[topper_index])
print("Topper Name:", student_names[topper_index])
print("Average Marks:", average_marks[topper_index])

print("\nTOP THREE STUDENTS")
for rank, index in enumerate(ranking_indexes[:3], start=1):
    print(rank, student_ids[index], student_names[index],
          "Average:", round(average_marks[index], 2),
          "Percentage:", round(percentages[index], 2), "%")


# 10. Rank Students by Average Marks
print("\n9. STUDENT RANKING")
print("-" * 60)

for rank, index in enumerate(ranking_indexes, start=1):
    print(rank, student_names[index], round(average_marks[index], 2))


# 11. Identify Students Requiring Improvement
print("\n10. STUDENTS REQUIRING IMPROVEMENT")
print("-" * 60)

needs_improvement = average_marks < 50

print("Student IDs:", student_ids[needs_improvement])
print("Student Names:", student_names[needs_improvement])


# 12. Subject-wise Performance Analysis
print("\n11. SUBJECT PERFORMANCE ANALYSIS")
print("-" * 60)

for i in range(len(subjects)):
    subject_marks = marks[:, i]

    print("\nSubject:", subjects[i])
    print("Average:", np.mean(subject_marks))
    print("Highest:", np.max(subject_marks))
    print("Lowest:", np.min(subject_marks))
    print("Standard Deviation:", np.std(subject_marks))


# 13. Final Class Statistics
print("\n12. CLASS STATISTICS")
print("-" * 60)

print("Class Average:", np.mean(average_marks))
print("Highest Average:", np.max(average_marks))
print("Lowest Average:", np.min(average_marks))
print("Number of Students Passed:", np.sum(passed_students))
print("Number of Students Failed:", np.sum(~passed_students))
pass_percentage = np.mean(passed_students) * 100
print("Class Pass Percentage:", round(pass_percentage, 2), "%")



