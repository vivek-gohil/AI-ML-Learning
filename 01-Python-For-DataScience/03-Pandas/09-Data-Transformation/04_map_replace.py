import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "FIN", "HR"],
    "Status": ["A", "A", "I", "A", "I"]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Map codes to full names
# --------------------------------------------------

# map() changes each value using a dictionary.
# A value that is not in the dictionary becomes missing.

department_names = {
    "IT": "Information Technology",
    "HR": "Human Resources",
    "FIN": "Finance"
}

df["DepartmentName"] = df["Department"].map(department_names)

print("\nDepartment Names:")
print(df)

# --------------------------------------------------
# 2. Replace selected values
# --------------------------------------------------

# replace() changes the values we name.
# Other values stay as they are.

df["Status"] = df["Status"].replace({
    "A": "Active",
    "I": "Inactive"
})

print("\nStatus Values Replaced:")
print(df)

# --------------------------------------------------
# 3. Replace one text value in a column
# --------------------------------------------------

df["Department"] = df["Department"].replace("FIN", "Finance")

print("\nFIN Replaced With Finance:")
print(df["Department"])

# --------------------------------------------------
# 4. map() and replace() are not the same
# --------------------------------------------------

# map() is often used to build a new column from a lookup.
# replace() is often used to correct values in place of the old text.

print("\nFinal Data:")
print(df)
