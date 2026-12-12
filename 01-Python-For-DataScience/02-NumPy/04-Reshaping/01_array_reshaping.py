
import numpy as np

# ====================================
# 1. Reshape
# ====================================

arr = np.arange(1, 13) 

print("----- ORIGINAL ARRAY -----")
print(arr)

reshaped = arr.reshape(3, 4) # Reshapes the array into a 3x4 matrix   

print("\n----- RESHAPED ARRAY (3,4) -----")
print(reshaped)
print("Shape:", reshaped.shape)


# ====================================
# 2. Reshape using -1
# ====================================

reshaped_auto = arr.reshape(3, -1) # Reshapes the array into a 3-row matrix, automatically determining the number of columns

print("\n----- RESHAPE USING -1 -----")
print(reshaped_auto)
print("Shape:", reshaped_auto.shape)


# ====================================
# 3. Flatten
# ====================================

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

flattened = matrix.flatten() # Flattens the 2D matrix into a 1D array

print("\n----- FLATTEN -----")
print(flattened)


# ====================================
# 4. Ravel
# ====================================

ravelled = matrix.ravel()  # Returns a flattened 1D array, but it is a view of the original array (changes to ravelled will affect the original matrix)

print("\n----- RAVEL -----")
print(ravelled)


# ====================================
# 5. Transpose
# ====================================

original = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

transposed = original.T

print("\n----- ORIGINAL MATRIX -----")
print(original)
print("Original Shape:", original.shape)

print("\n----- TRANSPOSED MATRIX -----")
print(transposed)
print("Transposed Shape:", transposed.shape)
