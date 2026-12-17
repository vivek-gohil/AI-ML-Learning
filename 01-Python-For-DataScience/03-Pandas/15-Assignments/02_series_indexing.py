import pandas as pd

# Create a Pandas Series of salaries, using employee IDs as the index.
# The employee names are included in the source data for reference; the Series
# stores only salaries as requested.
salaries = pd.Series(
    [32000, 45000, 58000, 72000, 85000, 52000, 41000, 95000],
    index=[201, 202, 203, 204, 205, 206, 207, 208],
    name="Salary",
)

# Use the employee ID label to display employee 204's salary.
print("Salary of employee 204 (loc):")
print(salaries.loc[204])

# Use integer position 3 (the fourth item) to display its salary.
print("\nSalary at position 3 (iloc):")
print(salaries.iloc[3])

# Select employees 201, 203, and 205 by their index labels.
print("\nSalaries for employees 201, 203, and 205 (loc):")
print(salaries.loc[[201, 203, 205]])

# Select positions 1, 3, and 5 by their integer positions.
print("\nSalaries at positions 1, 3, and 5 (iloc):")
print(salaries.iloc[[1, 3, 5]])

# Label-based slicing includes both endpoints: employee IDs 202 through 206.
print("\nSalaries for employees 202 through 206 (loc slice):")
print(salaries.loc[202:206])

# Position-based slicing excludes the stop position, so 2:6 selects 2 through 5.
print("\nSalaries at positions 2 through 5 (iloc slice):")
print(salaries.iloc[2:6])

# Use a negative position to access the last salary, and a negative slice to
# retrieve the final three salaries.
print("\nLast salary using negative indexing:")
print(salaries.iloc[-1])
print("\nLast three salaries using negative slicing:")
print(salaries.iloc[-3:])

# Update employee 205's salary by its index label.
salaries.loc[205] = 90000

# Update the salary at position 0 using integer position indexing.
salaries.iloc[0] = 35000

# Display the Series after both updates.
print("\nFinal salary Series:")
print(salaries)
