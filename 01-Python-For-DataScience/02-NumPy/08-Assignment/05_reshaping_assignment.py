import numpy as np

# 1. Create an array containing numbers 1–24 and reshape it into a 4 × 6 matrix.
print("1. Create an array containing numbers 1–24 and reshape it into a 4 × 6 matrix.")
arr = np.arange(1, 25).reshape(4, 6)
print("1. 4x6 Matrix:\n", arr)

print()

# 2. Reshape the above matrix into a 3 × 8 matrix.
print("2. Reshape the above matrix into a 3 × 8 matrix.")
reshaped_matrix = arr.reshape(3, 8) 
print("2. 3x8 Matrix:\n", reshaped_matrix)

print()

# 3. Reshape the array into 2 × 3 × 4 dimensions.
print("3. Reshape the array into 2 × 3 × 4 dimensions.")
reshaped_3d = arr.reshape(2, 3, 4)
print("3. 2x3x4 3D Array:\n", reshaped_3d)

print()

# 4. Use -1 to reshape the array into 4 rows.
print("4. Use -1 to reshape the array into 4 rows.")
reshaped_auto = arr.reshape(4, -1)
print("4. Reshaped with -1 (4 rows):\n", reshaped_auto)

print()

# 5. Create a 3 × 3 matrix and convert it into 1D using flatten().
print("5. Create a 3 × 3 matrix and convert it into 1D using flatten().")
matrix_3x3 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
flattened_array = matrix_3x3.flatten()
print("5. Flattened Array:", flattened_array)

# 6. Create a 4 × 4 matrix and convert it into 1D using ravel().
print("\n6. Create a 4 × 4 matrix and convert it into 1D using ravel().")
matrix_4x4 = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])
ravelled_array = matrix_4x4.ravel()
print("6. Ravelled Array:", ravelled_array)

# 7. Create a 3 × 4 matrix and transpose it.
print("\n7. Create a 3 × 4 matrix and transpose it.")
matrix_3x4 = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
transposed_matrix = matrix_3x4.T # Transposes the 3x4 matrix into a 4x3 matrix
print("7. Transposed Matrix:\n", transposed_matrix)

print()

# 8. Display the original and transposed shapes.
print("8. Display the original and transposed shapes.")
print("Original Shape:", matrix_3x4.shape)
print("Transposed Shape:", transposed_matrix.shape)

print()

# 9.Demonstrate the difference between flatten() and ravel() by modifying their output arrays.
print("9. Demonstrate the difference between flatten() and ravel() by modifying their output arrays.")
# Using ravel()
ravelled_array = matrix_3x4.ravel()
ravelled_array[1] = 200
print("Modified ravelled array:")
print(ravelled_array)
print("Original matrix:")
print(matrix_3x4)  

print()

# You have a dataset containing 60 records and 5 features.
# 1. Create a NumPy array containing 300 values.
# 2. Reshape it into (60, 5).
dataset = np.arange(300).reshape(60, 5)

# 3. Transpose the dataset.
transposed_dataset = dataset.T

# 4. Display the shapes before and after transpose.
print("Original Shape:", dataset.shape)
print("Transposed Shape:", transposed_dataset.shape)

# 5. Flatten the transposed array.
flattened_transposed = transposed_dataset.flatten()

# Explain why the total number of elements remains unchanged.
print("Flattened Transposed Array:", flattened_transposed)
print("Total elements in original dataset:", dataset.size)
print("Total elements in flattened transposed array:", flattened_transposed.size)