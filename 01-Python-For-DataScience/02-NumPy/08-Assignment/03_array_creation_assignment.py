import numpy as np
# Create an array containing numbers from 1 to 50 using arage().
arr = np.arange(1, 51)
print("Array:", arr)

print()

# Generate even numbers between 2 and 100 using arange().
even_numbers = np.arange(2, 101, 2)
print("Even Numbers:", even_numbers)

print()

# Create a 5 × 5 matrix filled with zeros.
zero_matrix = np.zeros((5, 5))
print("5x5 Zero Matrix:\n", zero_matrix)

print()

# Create a 3 × 3 matrix filled with ones.
one_matrix = np.ones((3, 3))
print("3x3 One Matrix:\n", one_matrix)

print()

# Generate 20 equally spaced values between 0 and 100 using linspace().
equally_spaced_values = np.linspace(0, 100, 20)
print("Equally Spaced Values:", equally_spaced_values)

print()

# Create a 4 × 4 matrix filled with the value 7 using full().
filled_matrix = np.full((4, 4), 7)
print("4x4 Matrix Filled with 7:\n", filled_matrix)

print()

# Create a floating-point array using array() and explicitly specify its data type.
float_array = np.array([1.0, 2.0, 3.0], dtype=np.float64)
print("Floating Point Array:", float_array)

print()

# Generate numbers from 100 down to 10 in descending order using arange().
descending_array = np.arange(100, 9, -10)
print("Descending Array:", descending_array)

print()

#Create an array containing 101 equally spaced values between -5 and 5.
equally_spaced_values_2 = np.linspace(-5, 5, 101)
print("Equally Spaced Values (101):", equally_spaced_values_2)


