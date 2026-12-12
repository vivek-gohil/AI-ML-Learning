
import numpy as np

# 1. Basic Arithmetic Operations
print("1. Basic Arithmetic Operations")

arr = np.array([10, 20, 30, 40])

print("Original Array:", arr)
print("Addition:", arr + 5)
print("Subtraction:", arr - 5)
print("Multiplication:", arr * 2)
print("Division:", arr / 2)
print("Power:", arr ** 2)


# 2. Square Root, Square and Power
print("\n2. Square Root, Square and Power")

numbers = np.array([4, 9, 16, 25])

print("Original Array:", numbers)
print("Square Root:", np.sqrt(numbers))
print("Square:", np.square(numbers))
print("Power 3:", np.power(numbers, 3))


# 3. Absolute Values
print("\n3. Absolute Values")

values = np.array([-10, -20, 30, -40, 50])

print("Original Array:", values)
print("Absolute Values:", np.abs(values))


# 4. Rounding Operations
print("\n4. Rounding Operations")

decimal_values = np.array([10.25, 20.75, 30.12, 40.89])

print("Original Values:", decimal_values)
print("Round:", np.round(decimal_values))
print("Floor:", np.floor(decimal_values))
print("Ceil:", np.ceil(decimal_values))


# 5. Round to Specific Decimal Places
print("\n5. Rounding to Specific Decimal Places")

prices = np.array([100.4567, 200.6789, 300.1234])

print("Original Prices:", prices)
print("Round to 0 decimals:", np.round(prices, 0))
print("Round to 1 decimal:", np.round(prices, 1))
print("Round to 2 decimals:", np.round(prices, 2))


# 6. Exponential and Logarithmic Operations
print("\n6. Exponential and Logarithmic Operations")

numbers = np.array([1, 2, 3, 4])

print("Original Array:", numbers)
print("Exponential:", np.exp(numbers))
print("Natural Logarithm:", np.log(numbers))


# 7. Practical Example: Employee Bonus Calculation
print("\n7. Employee Bonus Calculation")

salaries = np.array([30000, 45000, 60000, 80000])

bonus = salaries * 0.10
updated_salary = salaries + bonus

print("Original Salary:", salaries)
print("Bonus:", bonus)
print("Updated Salary:", updated_salary)


# 8. Practical Example: Product Discount and GST
print("\n8. Product Discount and GST Calculation")

product_prices = np.array([1000, 2000, 3000, 4000])

discount = product_prices * 0.05
discounted_prices = product_prices - discount

gst = discounted_prices * 0.18
final_prices = discounted_prices + gst

print("Original Prices:", product_prices)
print("Discount:", discount)
print("Discounted Prices:", discounted_prices)
print("GST:", gst)
print("Final Prices:", np.round(final_prices, 2))
