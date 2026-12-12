import pandas as pd

# Employee names keyed by ID
names = {
    101: "Amit",
    102: "Priya",
    103: "Rahul",
    104: "Sneha",
    105: "Vijay",
    106: "Neha",
    107: "Karan",
    108: "Pooja",
    109: "Rohit",
    110: "Anjali",
}

# Salary Series with employee IDs as the index
salaries = pd.Series(
    [35000, 45000, 60000, 75000, 90000, 55000, 40000, 85000, 65000, 50000],
    index=[101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    name="Salary",
)

print("All employee salaries:")
print(salaries)

print("\nSalary of employee 105:", salaries.loc[105])
print("Total salary:", salaries.sum())
print("Average salary:", salaries.mean())
print("Minimum salary:", salaries.min())
print("Maximum salary:", salaries.max())
print("Median salary:", salaries.median())

print("\nEmployees earning more than ₹60,000:")
print(salaries[salaries > 60000])

print("\nEmployees earning between ₹40,000 and ₹70,000 (inclusive):")
print(salaries[salaries.between(40000, 70000)])

print("\nSalaries in ascending order:")
print(salaries.sort_values())

highest_id = salaries.idxmax()
print(
    f"\nHighest-paid employee: {names[highest_id]} "
    f"(ID {highest_id}), ₹{salaries.max():,}"
)
