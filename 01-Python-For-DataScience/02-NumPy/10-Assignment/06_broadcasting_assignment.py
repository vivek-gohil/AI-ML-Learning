import numpy as np

# 1	Add 10 to every element of a 1D array containing 10 numbers.
print("1. Add 10 to every element of a 1D array containing 10 numbers.")
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
result = arr + 10
print("Result:", result)

print()

# 2	Multiply every element of a 2D matrix by 5.
print("\n2. Multiply every element of a 2D matrix by 5.")
matrix = np.array([[1, 2], [3, 4]])
result = matrix * 5
print("Result:\n", result)

print()

# 3	Add two arrays of shape (5,).
print("\n3. Add two arrays of shape (5,).")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([6, 7, 8, 9, 10])
result = arr1 + arr2
print("Result:", result)

print()

# 4	Add a 1D array of shape (4,) to a 2D array of shape (3, 4).
print("\n4. Add a 1D array of shape (4,) to a 2D array of shape (3, 4).")
matrix = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
arr = np.array([100, 200, 300, 400])
result = matrix + arr
print("Result:\n", result)

print()

# 5	Add a column array of shape (3, 1) to a matrix of shape (3, 4).
print("\n5. Add a column array of shape (3, 1) to a matrix of shape (3, 4).")
matrix = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
column = np.array([[100], [200], [300]])
result = matrix + column
print("Result:\n", result)

print()

# 6	Subtract an array of feature means from a dataset of shape (5, 3).
print("\n6. Subtract an array of feature means from a dataset of shape (5, 3).")
data = np.array([[20, 30000, 2], [30, 50000, 5], [40, 70000, 8], [50, 90000, 11], [60, 110000, 14]])
feature_means = np.mean(data, axis=0)
normalized_data = data - feature_means
print("Feature Means:", feature_means)
print("Normalized Data:\n", normalized_data)

print()

# 7	Identify whether shapes (4, 5) and (5,) are compatible. Demonstrate with code.
print("\n7. Identifying compatibility between shapes (4, 5) and (5,).")
arr1 = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20]])
arr2 = np.array([100, 200, 300, 400, 500])
try:
    result = arr1 + arr2
    print("Result:\n", result)
except ValueError as e:
    print("Error:", e)

print()

# 8	Identify whether shapes (4, 5) and (4,) are compatible. Explain why.
print("\n8. Identifying compatibility between shapes (4, 5) and (4,).")
arr1 = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20]])
arr2 = np.array([100, 200, 300, 400])   
try:
    result = arr1 + arr2
    print("Result:\n", result)
except ValueError as e:
    print("Error:", e)


print()

# 9	Create two arrays with incompatible shapes and observe the error.
print("\n9. Creating two arrays with incompatible shapes.")
arr1 = np.array([[1, 2, 3], [4, 5, 6]])
arr2 = np.array([[10, 20], [30, 40], [50, 60]])
try:
    result = arr1 + arr2
    print("Result:\n", result)
except ValueError as e:
    print("Error:", e)