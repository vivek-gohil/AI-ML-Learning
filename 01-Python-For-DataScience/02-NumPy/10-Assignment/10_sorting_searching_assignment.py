import numpy as np

# 1. Create an array of 10 numbers and sort it in ascending order.

numbers = np.array([50, 10, 40, 20, 30, 70, 60, 90, 80, 100])
sorted_ascending = np.sort(numbers)
print("Ascending order:", sorted_ascending)

# 2. Sort the same array in descending order.
sorted_descending = np.sort(numbers)[::-1]
print("Descending order:", sorted_descending)

# 3. Create a 2D array of student marks and sort each row.
marks = np.array([[80, 60, 90], [70, 95, 85], [75, 65, 88]])
sorted_rows = np.sort(marks, axis=1)
print("Row-wise sorted:\n", sorted_rows)

# 4. Sort the columns of the same 2D array.
sorted_columns = np.sort(marks, axis=0)
print("Column-wise sorted:\n", sorted_columns)

# 5. Use np.argsort() to get the sorted indexes of employee salaries.
employee_salaries = np.array([45000, 30000, 60000, 50000])
sorted_indexes = np.argsort(employee_salaries)
print("Sorted indexes:", sorted_indexes)

# 6. Find the highest and lowest product prices using np.argmax() and np.argmin().
product_prices = np.array([1200, 800, 1500, 900, 2000])
highest_price_index = np.argmax(product_prices)
lowest_price_index = np.argmin(product_prices)
print("Highest price index:", highest_price_index)
print("Lowest price index:", lowest_price_index)
print("Highest Price:", product_prices[np.argmax(product_prices)])
print("Lowest Price:", product_prices[np.argmin(product_prices)])

# 7. Use np.where() to find all temperatures greater than 35.
temperatures = np.array([28, 32, 35, 25, 38, 30])
hot_days = np.where(temperatures > 35)

print("Hot day indexes:", hot_days[0])
print("Hot temperatures:", temperatures[hot_days])

# 8. Use np.searchsorted() to find the insertion position of 45 in [10, 20, 30, 40, 50, 60].
numbers = np.array([10, 20, 30, 40, 50, 60])
position = np.searchsorted(numbers, 45)
print("Insertion position of 45:", position)

# 9. Create employee IDs and salary arrays. Display employee records sorted by salary.
employee_ids = np.array([101, 102, 103, 104])
employee_salaries = np.array([50000, 60000, 55000, 65000])
sorted_salary_indexes = np.argsort(employee_salaries)
print("Sorted Employee IDs:", employee_ids[sorted_salary_indexes])
print("Sorted Salaries:", employee_salaries[sorted_salary_indexes])

# 10. Create an array of 10 student marks and identify the top three marks.
student_marks = np.array([85, 92, 78, 90, 88, 95, 80, 87, 91, 89])
top_three_indexes = np.argsort(student_marks)[-3:][::-1]
print("Top three marks:", student_marks[top_three_indexes])
