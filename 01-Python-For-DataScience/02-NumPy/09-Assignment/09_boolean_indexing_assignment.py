import numpy as np

# 1. Create an array of 10 employee salaries and select salaries greater than ₹50,000.
employee_salaries = np.array([30000, 45000, 55000, 75000, 90000, 35000, 65000, 85000, 40000, 70000])
high_salaries = employee_salaries[employee_salaries > 50000]
print("Salaries greater than ₹50,000:", high_salaries)


# 2. Select salaries less than ₹30,000.
low_salaries = employee_salaries[employee_salaries < 30000]
print("Salaries less than ₹30,000:", low_salaries)

# 3. Select salaries between ₹40,000 and ₹80,000.
mid_salaries = employee_salaries[(employee_salaries >= 40000) & (employee_salaries <= 80000)]
print("Salaries between ₹40,000 and ₹80,000:", mid_salaries)

# 4. Select salaries below ₹30,000 OR above ₹75,000.
extreme_salaries = employee_salaries[(employee_salaries < 30000) | (employee_salaries > 75000)]
print("Salaries below ₹30,000 OR above ₹75,000:", extreme_salaries)

# 5. Use the NOT operator to select salaries that are not greater than ₹50,000.
not_high_salaries = employee_salaries[~(employee_salaries > 50000)]
print("Salaries NOT greater than ₹50,000:", not_high_salaries)

# 6. Create a marks array and select all marks greater than or equal to 80.
marks = np.array([45, 65, 85, 35, 95])
high_marks = marks[marks >= 80]
print("Marks greater than or equal to 80:", high_marks)

# 7. Create a 2D array of 5 students and 3 subjects. Select all marks greater than 75.
student_marks = np.array([[80, 75, 90], [45, 55, 60], [90, 95, 85], [35, 40, 50], [85, 80, 90]])
high_student_marks = student_marks[student_marks > 75]
print("Student marks greater than 75:\n", high_student_marks)

# 8. Use np.where() to classify marks as Pass (50 or above) or Fail.
results = np.where(marks >= 50, "Pass", "Fail")
print("Classification of Marks:", results)

# 9. Use np.where() to find the indexes of marks greater than 90.
indexes = np.where(marks > 90)
print("Indexes where marks > 90:", indexes)

# 10. Use np.any() to check whether any student scored below 35.
any_low_marks = np.any(student_marks < 35)
print("Any student scored below 35:", any_low_marks)

# 11. Use np.all() to check whether all students scored at least 35.
all_high_marks = np.all(student_marks >= 35)
print("All students scored at least 35:", all_high_marks)

# 12. Create employee IDs and salary arrays. Display complete employee IDs and salaries for employees earning more than ₹60,000.
employee_ids = np.array([101, 102, 103, 104, 105])
employee_salaries = np.array([30000, 45000, 55000, 75000, 90000])
high_earners_ids = employee_ids[employee_salaries > 60000]
high_earners_salaries = employee_salaries[employee_salaries > 60000]
print("Employee IDs with salaries > ₹60,000:", high_earners_ids)
print("Salaries > ₹60,000:", high_earners_salaries)