
import pandas as pd

# ----------------------------------------
# 1. DataFrame using dictionary of lists
# ----------------------------------------

employee_data = {
    "EmployeeID": [101, 102, 103],
    "Name": ["Amit", "Priya", "Rahul"],
    "Salary": [45000, 50000, 60000]
}

employees_dict = pd.DataFrame(employee_data)

print("1. DataFrame using dictionary of lists:")
print(employees_dict)


# ----------------------------------------
# 2. DataFrame using list of dictionaries
# ----------------------------------------

employees_list_dict = [
    {"EmployeeID": 101, "Name": "Amit", "Salary": 45000},
    {"EmployeeID": 102, "Name": "Priya", "Salary": 50000},
    {"EmployeeID": 103, "Name": "Rahul", "Salary": 60000}
]

employees_from_records = pd.DataFrame(employees_list_dict)

print("\n2. DataFrame using list of dictionaries:")
print(employees_from_records)


# ----------------------------------------
# 3. DataFrame using list of lists
# ----------------------------------------

employees_list = [
    [101, "Amit", 45000],
    [102, "Priya", 50000],
    [103, "Rahul", 60000]
]

employees_from_lists = pd.DataFrame(
    employees_list,
    columns=["EmployeeID", "Name", "Salary"]
)

print("\n3. DataFrame using list of lists:")
print(employees_from_lists)


# ----------------------------------------
# 4. DataFrame using list of tuples
# ----------------------------------------

employees_tuples = [
    (101, "Amit", 45000),
    (102, "Priya", 50000),
    (103, "Rahul", 60000)
]

employees_from_tuples = pd.DataFrame(
    employees_tuples,
    columns=["EmployeeID", "Name", "Salary"]
)

print("\n4. DataFrame using list of tuples:")
print(employees_from_tuples)


# ----------------------------------------
# 5. DataFrame using Series
# ----------------------------------------

employee_names = pd.Series(
    ["Amit", "Priya", "Rahul"],
    index=[101, 102, 103]
)

employee_salaries = pd.Series(
    [45000, 50000, 60000],
    index=[101, 102, 103]
)

employees_from_series = pd.DataFrame({
    "Name": employee_names,
    "Salary": employee_salaries
})

print("\n5. DataFrame using Series:")
print(employees_from_series)


# ----------------------------------------
# 6. Missing keys in dictionary records
# ----------------------------------------

employees_with_missing_data = [
    {"EmployeeID": 101, "Name": "Amit", "Salary": 45000},
    {"EmployeeID": 102, "Name": "Priya"},
    {"EmployeeID": 103, "Name": "Rahul", "Salary": 60000}
]

employees_missing = pd.DataFrame(employees_with_missing_data)

print("\n6. DataFrame with missing values:")
print(employees_missing)
