# Scenario: Employee Management Dataset

# Create a DataFrame containing the following employee information.
# Employee ID	Name	Department	Salary	Experience
# 101	Amit	IT	45000	3
# 102	Priya	HR	50000	4
# 103	Rahul	IT	60000	5
# 104	Sneha	Finance	55000	4
# 105	Vijay	Sales	70000	6
# 106	Neha	IT	65000	5
# 107	Karan	HR	40000	2
# 108	Pooja	Sales	75000	7
# Requirements
# 1. Create a DataFrame using a Python dictionary.
# 2. Display the complete DataFrame.
# 3. Display the DataFrame index.
# 4. Display all column names.
# 5. Display the total number of employees.
# 6. Create another DataFrame using employee IDs as custom indexes.
# 7. Create two Series: employee names and salaries.
# 8. Create a DataFrame using these two Series.
# 9. Display the first three employees using head().
# 10. Display the last three employees using tail().
# Rules:
# - Use Pandas only.
# - Do not use NumPy.
# - Do not use any external CSV file.
# - Add comments explaining each operation.

import pandas as pd

# Reuse the employee ID label wherever it is needed.
EMPLOYEE_ID_COLUMN = "Employee ID"

# Store each employee column in a Python list inside a dictionary.
employee_data = {
    EMPLOYEE_ID_COLUMN: [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Vijay", "Neha", "Karan", "Pooja"],
    "Department": ["IT", "HR", "IT", "Finance", "Sales", "IT", "HR", "Sales"],
    "Salary": [45000, 50000, 60000, 55000, 70000, 65000, 40000, 75000],
    "Experience": [3, 4, 5, 4, 6, 5, 2, 7],
}

# Create the main DataFrame from the employee dictionary.
employees = pd.DataFrame(employee_data)

# Display every employee and all of their information.
print("Complete employee DataFrame:")
print(employees)

# Display the default row index assigned by Pandas.
print("\nDataFrame index:")
print(employees.index)

# Display the names of all DataFrame columns.
print("\nColumn names:")
print(employees.columns)

# Count the rows to get the total number of employees.
print("\nTotal number of employees:", len(employees))

# Create a second DataFrame with employee IDs as its custom row index.
employees_by_id = pd.DataFrame(
    {
        "Name": employee_data["Name"],
        "Department": employee_data["Department"],
        "Salary": employee_data["Salary"],
        "Experience": employee_data["Experience"],
    },
        index=employee_data[EMPLOYEE_ID_COLUMN],
)
employees_by_id.index.name = EMPLOYEE_ID_COLUMN

# Display the DataFrame whose row labels are employee IDs.
print("\nEmployees indexed by employee ID:")
print(employees_by_id)

# Create one Series for employee names, using the employee IDs as its index.
employee_names = pd.Series(employee_data["Name"], index=employee_data[EMPLOYEE_ID_COLUMN], name="Name")

# Create another Series for salaries with the same employee ID index.
employee_salaries = pd.Series(
    employee_data["Salary"], index=employee_data[EMPLOYEE_ID_COLUMN], name="Salary"
)

# Combine the name and salary Series into a DataFrame by matching their indexes.
name_salary = pd.DataFrame({"Name": employee_names, "Salary": employee_salaries})
name_salary.index.name = EMPLOYEE_ID_COLUMN

# Display the DataFrame built from the two Series.
print("\nNames and salaries DataFrame:")
print(name_salary)

# Display the first three employee rows with head().
print("\nFirst three employees:")
print(employees.head(3))

# Display the last three employee rows with tail().
print("\nLast three employees:")
print(employees.tail(3))
