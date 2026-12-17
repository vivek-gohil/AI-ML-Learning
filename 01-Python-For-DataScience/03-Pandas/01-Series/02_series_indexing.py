import pandas as pd

# Employee salary data
salaries = pd.Series(
    [35000, 45000, 60000, 75000, 90000], index=[101, 102, 103, 104, 105], name="Salary"
)

print("Original Salary Series:")
print(salaries)


# --------------------------------
# 1. Label-based indexing (loc)
# --------------------------------

print("\nAccess using loc:")

print("Employee 101:", salaries.loc[101])
print("Employee 103:", salaries.loc[103])

print("\nMultiple employees:")
print(salaries.loc[[101, 103, 105]])


# --------------------------------
# 2. Position-based indexing (iloc)
# --------------------------------

print("\nAccess using iloc:")

print("First employee:", salaries.iloc[0])
print("Third employee:", salaries.iloc[2])
print("Last employee:", salaries.iloc[4])

print("\nMultiple positions:")
print(salaries.iloc[[0, 2, 4]])


# --------------------------------
# 3. Slicing using loc
# --------------------------------

print("\nSlicing using loc:")
print(salaries.loc[102:104])


# --------------------------------
# 4. Slicing using iloc
# --------------------------------

print("\nSlicing using iloc:")
print(salaries.iloc[1:4])


# --------------------------------
# 5. Negative indexing
# --------------------------------

print("\nNegative indexing:")

print("Last salary:", salaries.iloc[-1])
print("Second last salary:", salaries.iloc[-2])


# --------------------------------
# 6. Updating values
# --------------------------------

salaries.loc[103] = 65000
salaries.iloc[0] = 40000

print("\nUpdated Salary Series:")
print(salaries)
