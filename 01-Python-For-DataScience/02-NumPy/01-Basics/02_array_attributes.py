import numpy as np

# ====================================
# 1. One Dimensional Array
# ====================================

arr1 = np.array([10, 20, 30, 40, 50])

print("----- 1D ARRAY -----")
print("Array:", arr1)
print("Dimensions:", arr1.ndim) # Returns the number of dimensions of the array
print("Shape:", arr1.shape) # Returns a tuple representing the dimensions of the array (for 1D array, it will be (n,) where n is the number of elements)
print("Size:", arr1.size) # Returns the total number of elements in the array (for 1D array, it will be equal to n)
print("Data Type:", arr1.dtype) # Returns the data type of the elements in the array (for this array, it will be int64 or int32 depending on the system architecture)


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
