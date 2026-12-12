import numpy as np

# ====================================
# 1. Scalar Broadcasting
# ====================================

arr = np.array([10, 20, 30, 40, 50])

print("----- SCALAR BROADCASTING -----")
print(arr + 5)
print(arr * 2)


# ====================================
# 2. Array-to-Array Broadcasting
# ====================================

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print("\n----- ARRAY BROADCASTING -----")
print(a + b)


# ====================================
# 3. 2D and 1D Broadcasting
# ====================================

matrix = np.array([[10, 20, 30], [40, 50, 60]])

values = np.array([1, 2, 3])

print("\n----- 2D AND 1D BROADCASTING -----")
print(matrix + values)


# ====================================
# 4. Column Broadcasting
# ====================================

column = np.array([[1], [2]])

print("\n----- COLUMN BROADCASTING -----")
print(matrix + column)


# ====================================
# 5. Broadcasting with Shapes
# ====================================

a = np.ones((3, 4))
b = np.ones((4,))

print("\n----- SHAPE COMPARISON -----")
print("A Shape:", a.shape)
print("B Shape:", b.shape)
print("Result Shape:", (a + b).shape)


# ====================================
# 6. Machine Learning Example
# ====================================

data = np.array([[20, 30000, 2], [30, 50000, 5], [40, 70000, 8]])

feature_means = np.mean(data, axis=0)

normalized_data = data - feature_means

print("\n----- FEATURE CENTERING -----")
print("Feature Means:", feature_means)
print("Normalized Data:\n", normalized_data)
