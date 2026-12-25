import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Salary": [50000, 45000, 60000, 55000],
    "Experience": [3, 2, 5, 4]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Apply a function to one column
# --------------------------------------------------

# This function adds a 10 percent increment.

def add_increment(salary):
    return salary * 1.10

df["NewSalary"] = df["Salary"].apply(add_increment)

print("\nSalary After Increment:")
print(df)

# --------------------------------------------------
# 2. Apply a function to each row
# --------------------------------------------------

# axis=1 sends one row at a time to the function.

def salary_label(row):
    if row["Salary"] >= 55000:
        return "High"
    return "Standard"

df["SalaryLabel"] = df.apply(salary_label, axis=1)

print("\nSalary Label Added:")
print(df)

# --------------------------------------------------
# 3. Apply a built-in function to every column
# --------------------------------------------------

numbers = df[["Salary", "Experience"]]

print("\nMaximum of Each Numeric Column:")
print(numbers.apply(max))

# --------------------------------------------------
# 4. Apply a function to each cell
# --------------------------------------------------

# applymap() is the older name.
# map() on a DataFrame applies a function to every cell.

print("\nExperience Doubled in a Separate Result:")
print(df[["Experience"]].map(lambda years: years * 2))
