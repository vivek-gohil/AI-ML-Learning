
import numpy as np

# ====================================
# 1. One Dimensional Array
# ====================================

arr1 = np.array([10, 20, 30, 40, 50])

print("----- 1D ARRAY -----")
print(arr1)
print("Dimensions:", arr1.ndim)


# ====================================
# 2. Two Dimensional Array
# ====================================

arr2 = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("\n----- 2D ARRAY -----")
print(arr2)
print("Dimensions:", arr2.ndim)


# ====================================
# 3. Three Dimensional Array
# ====================================

arr3 = np.array([
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
])

print("\n----- 3D ARRAY -----")
print(arr3)
print("Dimensions:", arr3.ndim)
