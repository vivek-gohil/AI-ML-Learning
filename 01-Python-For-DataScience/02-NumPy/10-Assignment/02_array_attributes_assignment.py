#Create an array containing 20 numbers. Display its ndim, shape, size and dtype.

import numpy as np

arr = np.array(range(20))
print("Array:", arr)
print("Dimensions:", arr.ndim)
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Data Type:", arr.dtype)

#Create a 2D array with 5 rows and 4 columns. Display all four attributes.
arr2d = np.array([[i + j for j in range(4)] for i in range(5)])
print("\n----- 2D ARRAY -----")
print("Array:\n", arr2d)
print("Dimensions:", arr2d.ndim)
print("Shape:", arr2d.shape)
print("Size:", arr2d.size)
print("Data Type:", arr2d.dtype)

#Create a 3D array with shape (2, 3, 4). Display all four attributes.
arr3d = np.array([[[i + j + k for k in range(4)] for j in range(3)] for i in range(2)])
print("\n----- 3D ARRAY -----")
print("Array:\n", arr3d)
print("Dimensions:", arr3d.ndim)
print("Shape:", arr3d.shape)
print("Size:", arr3d.size)
print("Data Type:", arr3d.dtype)

#Create a NumPy array containing decimal values such as 10.5, 20.5, 30.5. Identify its data type.
arr_decimal = np.array([10.5, 20.5, 30.5])
print("\n----- DECIMAL ARRAY -----")
print("Array:", arr_decimal)
print("Data Type:", arr_decimal.dtype)

#Create an integer array and convert it into a floating-point array using astype().
arr_int = np.array([1, 2, 3, 4, 5])
print("\n----- INTEGER ARRAY -----")
print("Array:", arr_int)
print("Data Type:", arr_int.dtype)

arr_float = arr_int.astype(np.float64)
print("\n----- FLOATING-POINT ARRAY -----")
print("Array:", arr_float)
print("Data Type:", arr_float.dtype)