
import pandas as pd

# Create Employee dataset
employees = {
    "EmployeeID": [101, 102, 103, 104, 105, 106, 107],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha", "Raj"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance"],
    "Salary": [50000, 45000, 60000, 55000, 40000, 70000, 65000],
    "Experience": [3, 2, 5, 4, 1, 6, 7]
}

# Convert dictionary into DataFrame
df = pd.DataFrame(employees)

print("Employee DataFrame:")
print(df)

# Get DataFrame shape
# Returns a tuple: (number of rows, number of columns)
print("\nDataFrame Shape:")
print(df.shape)

# Access number of rows using index 0
print("\nNumber of Rows:", df.shape[0])

# Access number of columns using index 1
print("Number of Columns:", df.shape[1])
