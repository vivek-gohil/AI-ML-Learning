import numpy as np

# 1. Create an array containing [4, 9, 16, 25, 36] and calculate its square root.
arr1 = np.array([4, 9, 16, 25, 36])
sqrt_arr1 = np.sqrt(arr1)

# 2. Calculate the square of [2, 3, 4, 5, 6].
arr2 = np.array([2, 3, 4, 5, 6])
square_arr2 = np.square(arr2)

# 3. Calculate the cube of [1, 2, 3, 4, 5] using np.power().
arr3 = np.array([1, 2, 3, 4, 5])
cube_arr3 = np.power(arr3, 3)

# 4. Find the absolute values of [-10, -20, 30, -40, 50].
arr4 = np.array([-10, -20, 30, -40, 50])
abs_arr4 = np.abs(arr4)

# 5. Round [10.25, 20.75, 30.12, 40.89] to two decimal places.
arr5 = np.array([10.25, 20.75, 30.12, 40.89])
rounded_arr5 = np.round(arr5, 2)

# 6. Apply np.floor() and np.ceil() to [12.3, 15.8, 20.1, 25.9].
arr6 = np.array([12.3, 15.8, 20.1, 25.9])
floor_arr6 = np.floor(arr6)
ceil_arr6 = np.ceil(arr6)

# 7. Calculate the 15% bonus for employee salaries [25000, 35000, 45000, 55000, 65000].
salaries = np.array([25000, 35000, 45000, 55000, 65000])
bonus = salaries * 0.15

# 8. Calculate the updated salaries after adding the bonus.
updated_salaries = salaries + bonus

# 9. Create an array of five decimal values and experiment with np.round() using 0, 1 and 2 decimal places.
arr9 = np.array([1.234, 2.345, 3.456, 4.567, 5.678])
rounded_arr9_0 = np.round(arr9, 0)
rounded_arr9_1 = np.round(arr9, 1)
rounded_arr9_2 = np.round(arr9, 2)

# 10 Given an array of product prices, calculate a 5% discount and then add 18% GST to the discounted prices.
product_prices = np.array([1000, 2000, 3000, 4000])
discount = product_prices * 0.05
discounted_prices = product_prices - discount
gst = discounted_prices * 0.18
final_prices = discounted_prices + gst

# Print the results
print("1. Square Root:", sqrt_arr1)
print("2. Square:", square_arr2)
print("3. Cube:", cube_arr3)
print("4. Absolute Values:", abs_arr4)
print("5. Rounded to 2 decimals:", rounded_arr5)
print("6. Floor:", floor_arr6)
print("   Ceil:", ceil_arr6)
print("7. Bonus:", bonus)
print("8. Updated Salaries:", updated_salaries)
print("9. Rounded to 0 decimals:", rounded_arr9_0)
print("   Rounded to 1 decimal:", rounded_arr9_1)
print("   Rounded to 2 decimals:", rounded_arr9_2)
print("10. Final Prices after Discount and GST:", final_prices)


