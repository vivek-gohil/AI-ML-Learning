import pandas as pd

# ==========================================
# 1. Creating Series using List
# ==========================================

print("1. SERIES USING LIST")
salaries = [30000, 45000, 55000, 75000, 90000]
salary_series = pd.Series(salaries)
print(salary_series)

# ==========================================
# 2. Creating Series with Custom Index
# ==========================================

print("\n2. SERIES WITH CUSTOM INDEX")
employee_ids = [101, 102, 103, 104, 105]
salary_series = pd.Series(salaries, index=employee_ids)
print(salary_series)


# ==========================================
# 3. Creating Series using Dictionary
# ==========================================

print("\n3. SERIES USING DICTIONARY")
employee_salaries = {"Amit": 30000, "Priya": 45000, "Rahul": 55000, "Sneha": 75000}
salary_series = pd.Series(employee_salaries)
print(salary_series)


# ==========================================
# 4. Accessing Series Elements
# ==========================================

print("\n4. ACCESSING SERIES ELEMENTS")
print("First Salary:", salary_series.iloc[0])
print("Second Salary:", salary_series.iloc[1])
print("Salary of Rahul:", salary_series.loc["Rahul"])


# ==========================================
# 5. Mathematical Operations
# ==========================================

print("\n5. MATHEMATICAL OPERATIONS")
print("Total Salary:", salary_series.sum())
print("Average Salary:", salary_series.mean())
print("Maximum Salary:", salary_series.max())
print("Minimum Salary:", salary_series.min())
print("Median Salary:", salary_series.median())


# ==========================================
# 6. Filtering Series
# ==========================================

print("\n6. FILTERING SERIES")
high_salaries = salary_series[salary_series > 50000]
print("Employees earning above 50000:")
print(high_salaries)


# ==========================================
# 7. Series Attributes
# ==========================================

print("\n7. SERIES ATTRIBUTES")
print("Number of Elements:", salary_series.size)
print("Data Type:", salary_series.dtype)
print("Index:", salary_series.index)
