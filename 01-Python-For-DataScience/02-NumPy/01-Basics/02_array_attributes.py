import numpy as np

# ====================================
# 1. One Dimensional Array
# ====================================

arr1 = np.array([10, 20, 30, 40, 50])

print("----- 1D ARRAY -----")
print("Array:", arr1)
print("Dimensions:", arr1.ndim)
print("Shape:", arr1.shape)
print("Size:", arr1.size)
print("Data Type:", arr1.dtype)


# ====================================
# 2. Two Dimensional Array
# ====================================

arr2 = np.array([[10, 20, 30], [40, 50, 60]])

print("\n----- 2D ARRAY -----")
print("Array:\n", arr2)
print("Dimensions:", arr2.ndim)
print("Shape:", arr2.shape)
print("Size:", arr2.size)
print("Data Type:", arr2.dtype)


# ====================================
# 3. Three Dimensional Array
# ====================================

arr3 = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

print("\n----- 3D ARRAY -----")
print("Array:\n", arr3)
print("Dimensions:", arr3.ndim)
print("Shape:", arr3.shape)
print("Size:", arr3.size)
print("Data Type:", arr3.dtype)
