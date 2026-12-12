import numpy as np

# 1. Boolean Conditions
print("1. Boolean Conditions")

salaries = np.array([25000, 35000, 45000, 55000, 65000])

print("Salaries:", salaries)
print("Salary > 40000:", salaries > 40000)
print("Salary < 40000:", salaries < 40000)


# 2. Filter Values
print("\n2. Filter Values")
high_salaries = salaries[salaries > 40000]
print("Salaries greater than 40000:", high_salaries)


# 3. Filter Using Multiple Conditions
print("\n3. Multiple Conditions")
salaries = np.array([25000, 35000, 45000, 55000, 65000, 75000])
result = salaries[(salaries >= 40000) & (salaries <= 70000)]
print("Salaries between 40000 and 70000:", result)

# OR condition
result = salaries[(salaries < 30000) | (salaries > 70000)]
print("Salaries below 30000 or above 70000:", result)


# 4. Boolean NOT Operator
print("\n4. Boolean NOT Operator")
result = salaries[~(salaries > 50000)]
print("Salaries NOT greater than 50000:", result)


# 5. Filter 2D Array
print("\n5. Filter 2D Array")
marks = np.array([[80, 75, 90], [45, 55, 60], [90, 95, 85], [35, 40, 50]])
print("Marks Dataset:\n", marks)
high_marks = marks[marks > 80]
print("Marks greater than 80:", high_marks)


# 6. Filter Rows Using a Condition
print("\n6. Filter Complete Rows")
student_data = np.array([[101, 80, 75], [102, 45, 55], [103, 90, 95], [104, 35, 40]])

# Select students whose first subject marks are >= 50
selected_students = student_data[student_data[:, 1] >= 50]
print("Selected Student Records:\n", selected_students)


# 7. np.where() - Replace Values
print("\n7. np.where() - Pass or Fail")
marks = np.array([45, 65, 85, 35, 95])
results = np.where(marks >= 50, "Pass", "Fail")
print("Marks:", marks)
print("Results:", results)


# 8. np.where() - Find Indexes
print("\n8. np.where() - Find Indexes")
indexes = np.where(marks >= 80)
print("Indexes where marks >= 80:", indexes)


# 9. np.any() and np.all()
print("\n9. np.any() and np.all()")
print("Any mark >= 90:", np.any(marks >= 90))
print("All marks >= 35:", np.all(marks >= 35))


# 10. Practical Example - Employee Filtering
print("\n10. Employee Filtering")
employee_ids = np.array([101, 102, 103, 104, 105])
employee_salaries = np.array([30000, 45000, 55000, 75000, 90000])

# Find employees earning more than 50000
condition = employee_salaries > 50000

print("Employee IDs:", employee_ids[condition])
print("Employee Salaries:", employee_salaries[condition])

# Find employees earning between 40000 and 80000
condition = (employee_salaries >= 40000) & (employee_salaries <= 80000)

print("Employees earning between 40000 and 80000:")
print("Employee IDs:", employee_ids[condition])
print("Employee Salaries:", employee_salaries[condition])
