import numpy as np

# 1. Create an array of 15 numbers. Extract the first five elements.
print("1. Create an array of 15 numbers. Extract the first five elements.")
arr = np.arange(1, 16)
first_five = arr[:5]
print("First Five Elements:", first_five)

print()

# 2. Extract the last five elements using negative indexing.
print("2. Extract the last five elements using negative indexing.")
last_five = arr[-5:]
print("Last Five Elements:", last_five)

print()

# 3. Extract every alternate element from the array.
print("3. Extract every alternate element from the array.")
alternate_elements = arr[::2]
print("Alternate Elements:", alternate_elements)

print()

# 4. Reverse the array using slicing.
print("4. Reverse the array using slicing.")
reversed_arr = arr[::-1]
print("Reversed Array:", reversed_arr)

print()

# 5. Create a 5 × 4 matrix containing numbers from 1 to 20. Extract the third row.
print("5. Create a 5 × 4 matrix containing numbers from 1 to 20. Extract the third row.")
matrix = np.arange(1, 21).reshape(5, 4)
third_row = matrix[2]
print("Third Row:", third_row)

# 6. Extract the second column from the matrix.
print("\n6. Extract the second column from the matrix.")    
second_column = matrix[:, 1]
print("Second Column:", second_column)

# 7. Extract the first three rows and first two columns.
print("\n7. Extract the first three rows and first two columns.")
sub_matrix = matrix[:3, :2]
print("Sub-matrix (First 3 Rows, First 2 Columns):\n", sub_matrix)

# 8. Create a 3D array with shape (2, 3, 4). Access the element at [1, 2, 3].
print("\n8. Create a 3D array with shape (2, 3, 4). Access the element at [1, 2, 3].")
array_3d = np.arange(1, 25).reshape(2, 3, 4)
element = array_3d[1, 2, 3]
print("Element at [1, 2, 3]:", element)

print()

# 9. Create a 3D array with shape (2, 3, 4). Access the element at [1, 2, 3].
print("\n9. Create a 3D array with shape (2, 3, 4). Access the element at [1, 2, 3].")
array_3d = np.arange(1, 25).reshape(2, 3, 4)
element = array_3d[1, 2, 3]
print("Element at [1, 2, 3]:", element)

# 10. Extract the first matrix from the 3D array.
print("\n10. Extract the first matrix from the 3D array.")
first_matrix = array_3d[0]
print("First Matrix:\n", first_matrix)

# 11. Create an employee salary array and extract only the salaries between ₹50,000 and ₹80,000 using slicing. Also try solving it using a Boolean condition; we'll study Boolean indexing later.
employee_salaries = np.array([45000, 55000, 65000, 75000, 85000, 95000])
print("Employee Salaries:", employee_salaries)

# Using slicing
salaries_between = employee_salaries[(employee_salaries >= 50000) & (employee_salaries <= 80000)]
print("Salaries between ₹50,000 and ₹80,000:", salaries_between)

# Using Boolean indexing
mask = (employee_salaries >= 50000) & (employee_salaries <= 80000)
boolean_salaries = employee_salaries[mask]
print("Salaries between ₹50,000 and ₹80,000 (Boolean Indexing):", boolean_salaries)


