import pandas as pd

# Create an employee dataset.
employees = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 70000]
}

df = pd.DataFrame(employees)

print("Employee Data:")
print(df)

# --------------------------------------------------
# 1. Create a groupby object
# --------------------------------------------------

# groupby() splits the rows by Department.
# It does not show the summary until we ask for one.

grouped = df.groupby("Department")

print("\nGroup Names:")
print(list(grouped.groups.keys()))

# --------------------------------------------------
# 2. See which rows belong to each group
# --------------------------------------------------

print("\nRow Labels in Each Group:")
print(grouped.groups)

# --------------------------------------------------
# 3. Get one group
# --------------------------------------------------

print("\nIT Group:")
print(grouped.get_group("IT"))

# --------------------------------------------------
# 4. Count rows in each group
# --------------------------------------------------

print("\nRows in Each Department:")
print(grouped.size())

# --------------------------------------------------
# 5. Calculate a simple group summary
# --------------------------------------------------

print("\nAverage Salary by Department:")
print(grouped["Salary"].mean())
