import numpy as np

# 1. Create an array of 10 product prices and calculate the total price.

product_prices = np.array([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000])
total_price = np.sum(product_prices)

# 2. Calculate the average price using np.mean().
average_price = np.mean(product_prices)

# 3. Find the median of the prices.
median_price = np.median(product_prices)

# 4. Find the minimum and maximum prices.
min_price = np.min(product_prices)
max_price = np.max(product_prices)

# 5. Calculate standard deviation and variance.
std_deviation = np.std(product_prices)
variance = np.var(product_prices)

# 6. Calculate the 25th, 50th and 75th percentiles.
percentile_25 = np.percentile(product_prices, 25)
percentile_50 = np.percentile(product_prices, 50)
percentile_75 = np.percentile(product_prices, 75)

# 7. Find the index of the most expensive product using np.argmax().
max_price_index = np.argmax(product_prices)

# 8. Create a 2D array representing marks of 5 students in 4 subjects.
marks = np.array([[80, 75, 90, 85],
                   [85, 95, 88, 92],
                   [70, 65, 75, 70],
                   [90, 85, 95, 88],
                   [75, 80, 85, 80]])

# 9. Calculate subject-wise average marks using axis=0.
subject_averages = np.mean(marks, axis=0)

# 10. Calculate student-wise average marks using axis=1.
student_averages = np.mean(marks, axis=1)

# 11. Find the highest marks in each subject.
highest_marks = np.max(marks, axis=0)

# 12. Find the lowest marks in each subject.
lowest_marks = np.min(marks, axis=0)

# Print the results
print("1. Total Price:", total_price)
print("2. Average Price:", average_price)
print("3. Median Price:", median_price)
print("4. Minimum Price:", min_price)
print("5. Maximum Price:", max_price)
print("6. Standard Deviation:", std_deviation)
print("7. Variance:", variance)
print("8. 25th Percentile:", percentile_25)
print("9. 50th Percentile:", percentile_50)
print("10. 75th Percentile:", percentile_75)
print("11. Index of Maximum Price:", max_price_index)
print("12. Subject-wise Averages:", subject_averages)
print("13. Student-wise Averages:", student_averages)
print("14. Highest Marks per Subject:", highest_marks)
print("15. Lowest Marks per Subject:", lowest_marks)

# Create a dataset of employee salaries across three departments. Calculate each department's average salary and identify which department has the highest average.
department_salaries = np.array([[50000, 55000, 60000],
                                    [60000, 65000, 70000],
                                    [55000, 60000, 65000]]) 

department_averages = np.mean(department_salaries, axis=1)
highest_avg_department_index = np.argmax(department_averages)
print("16. Department Averages:", department_averages)
print("17. Department with Highest Average:", highest_avg_department_index)

