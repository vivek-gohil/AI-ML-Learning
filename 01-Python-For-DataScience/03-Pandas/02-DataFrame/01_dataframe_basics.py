
import pandas as pd

# ----------------------------------------
# 1. Create DataFrame using dictionary
# ----------------------------------------

employees = pd.DataFrame({
    "employeeId": [101, 102, 103, 104, 105],
    "name": ["Amit", "Priya", "Rahul", "Sneha", "Vijay"],
    "department": ["IT", "HR", "IT", "Finance", "Sales"],
    "salary": [45000, 50000, 60000, 55000, 70000]
})

print("Employee DataFrame:")
print(employees)


# ----------------------------------------
# 2. Display index and columns
# ----------------------------------------

print("\nDataFrame Index:")
print(employees.index)

print("\nDataFrame Columns:")
print(employees.columns)


# ----------------------------------------
# 3. Display number of rows
# ----------------------------------------

print("\nNumber of employees:")
print(len(employees))


# ----------------------------------------
# 4. Create DataFrame with custom index
# ----------------------------------------

employees_custom_index = pd.DataFrame(
    {
        "name": ["Amit", "Priya", "Rahul"],
        "salary": [45000, 50000, 60000]
    },
    index=[101, 102, 103]
)

print("\nDataFrame with custom index:")
print(employees_custom_index)


# ----------------------------------------
# 5. Create DataFrame using Series
# ----------------------------------------

names = pd.Series(
    ["Amit", "Priya", "Rahul"],
    index=[101, 102, 103]
)

salaries = pd.Series(
    [45000, 50000, 60000],
    index=[101, 102, 103]
)

employees_from_series = pd.DataFrame({
    "name": names,
    "salary": salaries
})

print("\nDataFrame created using Series:")
print(employees_from_series)


# ----------------------------------------
# 6. Display first and last rows
# ----------------------------------------

print("\nFirst two employees:")
print(employees.head(2))

print("\nLast two employees:")
print(employees.tail(2))
