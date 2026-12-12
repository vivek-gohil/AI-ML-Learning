import numpy as np

# 1. Create an array of employee salaries
print("1. Employee Salary Dataset")

salaries = np.array(
    [25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000]
)

print("Salaries:", salaries)


# 2. Sum and Average
print("\n2. Sum and Average")

print("Total Salary:", np.sum(salaries))
print("Average Salary:", np.mean(salaries))


# 3. Median
print("\n3. Median")

print("Median Salary:", np.median(salaries))


# 4. Minimum and Maximum
print("\n4. Minimum and Maximum")

print("Minimum Salary:", np.min(salaries))
print("Maximum Salary:", np.max(salaries))


# 5. Standard Deviation and Variance
print("\n5. Standard Deviation and Variance")

print("Standard Deviation:", np.std(salaries))
print("Variance:", np.var(salaries))


# 6. Percentiles
print("\n6. Percentiles")

print("25th Percentile:", np.percentile(salaries, 25))
print("50th Percentile:", np.percentile(salaries, 50))
print("75th Percentile:", np.percentile(salaries, 75))


# 7. Index of Minimum and Maximum Values
print("\n7. Index of Minimum and Maximum Values")

print("Index of Minimum Salary:", np.argmin(salaries))
print("Index of Maximum Salary:", np.argmax(salaries))


# 8. Statistical Operations on a 2D Array
print("\n8. Statistical Operations on a 2D Array")

marks = np.array([[80, 75, 90], [85, 95, 88], [70, 65, 75], [90, 85, 95]])

print("Marks Dataset:\n", marks)

# Overall statistics
print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))

# Statistics column-wise (subject-wise)
print("Subject-wise Average:", np.mean(marks, axis=0))

# Statistics row-wise (student-wise)
print("Student-wise Average:", np.mean(marks, axis=1))


# 9. Find the highest and lowest marks subject-wise
print("\n9. Subject-wise Minimum and Maximum")

print("Maximum Marks:", np.max(marks, axis=0))
print("Minimum Marks:", np.min(marks, axis=0))


# 10. Find the highest and lowest marks student-wise
print("\n10. Student-wise Minimum and Maximum")

print("Maximum Marks:", np.max(marks, axis=1))
print("Minimum Marks:", np.min(marks, axis=1))
