
import numpy as np

# ====================================
# 1. np.array() - Creates a NumPy array from a Python list or tuple.
# ====================================

arr1 = np.array([10, 20, 30, 40, 50])

print("----- np.array() -----")
print(arr1)


# ====================================
# 2. np.arange() - Creates a NumPy array with evenly spaced values within a given range.
# ====================================

arr2 = np.arange(1, 11)

print("\n----- np.arange() -----")
print(arr2)


# ====================================
# 3. np.zeros() - Creates a NumPy array filled with zeros of a specified shape.
# ====================================

arr3 = np.zeros((3, 3)) # Creates a 3x3 array filled with zeros

print("\n----- np.zeros() -----")
print(arr3)


# ====================================
# 4. np.ones() - Creates a NumPy array filled with ones of a specified shape and data type.
# ====================================

arr4 = np.ones((2, 4), dtype=int) # Creates a 2x4 array filled with ones of integer data type.

print("\n----- np.ones() -----")
print(arr4)


# ====================================
# 5. np.linspace() - Creates a NumPy array with a specified number of evenly spaced values over a given interval.
# ====================================

arr5 = np.linspace(0, 100, 11) # Creates an array of 11 evenly spaced values from 0 to 100.

print("\n----- np.linspace() -----") 
print(arr5)


# ====================================
# 6. np.full() - Creates a NumPy array filled with a specified value of a given shape.
# ====================================

arr6 = np.full((3, 3), 100) # Creates a 3x3 array filled with the value 100.

print("\n----- np.full() -----")
print(arr6)
