import numpy as np

# 1. Sorting a 1D Array
print("1. Sorting a 1D Array")

numbers = np.array([50, 10, 40, 20, 30])

print("Original:", numbers)
print("Ascending:", np.sort(numbers))
print("Descending:", np.sort(numbers)[::-1])


# 2. Sorting a 2D Array
print("\n2. Sorting a 2D Array")

marks = np.array([
    [80, 60, 90],
    [70, 95, 85],
    [75, 65, 88]
])

print("Original:\n", marks)
print("Row-wise sorting:\n", np.sort(marks, axis=1))
print("Column-wise sorting:\n", np.sort(marks, axis=0))


# 3. Using argsort()
print("\n3. Using argsort()")

salaries = np.array([45000, 30000, 60000, 50000])

indexes = np.argsort(salaries)

print("Original Salaries:", salaries)
print("Sorted Indexes:", indexes)
print("Sorted Salaries:", salaries[indexes])


# 4. Using argmax() and argmin()
print("\n4. Using argmax() and argmin()")

prices = np.array([1200, 800, 1500, 900, 2000])

print("Highest Price:", np.max(prices))
print("Highest Price Index:", np.argmax(prices))
print("Lowest Price:", np.min(prices))
print("Lowest Price Index:", np.argmin(prices))


# 5. Searching with where()
print("\n5. Searching with where()")

temperatures = np.array([28, 32, 35, 25, 38, 30])

hot_days = np.where(temperatures > 30)

print("Hot Day Indexes:", hot_days[0])
print("Hot Temperatures:", temperatures[hot_days])


# 6. Searching with searchsorted()
print("\n6. Searching with searchsorted()")

numbers = np.array([10, 20, 30, 40, 50])

position = np.searchsorted(numbers, 35)

print("Sorted Array:", numbers)
print("Insertion Position of 35:", position)


# 7. Sorting Employee Records by Salary
print("\n7. Sorting Employee Records by Salary")

employee_ids = np.array([101, 102, 103, 104, 105])
employee_salaries = np.array([45000, 30000, 60000, 50000, 40000])

sorted_indexes = np.argsort(employee_salaries)

print("Employee IDs:", employee_ids)
print("Original Salaries:", employee_salaries)

print("Employees Sorted by Salary:")
print("Employee IDs:", employee_ids[sorted_indexes])
print("Salaries:", employee_salaries[sorted_indexes])
