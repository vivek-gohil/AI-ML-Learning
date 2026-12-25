import pandas as pd

# Create a student marks dataset.
students = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan", "Neha"],
    "Math": [78, 85, 92, 66, 74, 88],
    "Age": [20, 21, 19, 22, 20, 23]
}

df = pd.DataFrame(students)

print("Student Data:")
print(df)

# --------------------------------------------------
# 1. Filter a number range
# --------------------------------------------------

# between() keeps values from the start to the end.
# Both ends are included by default.

print("\nMath Marks From 70 to 85:")
print(df[df["Math"].between(70, 85)])

# --------------------------------------------------
# 2. Exclude the end values
# --------------------------------------------------

# inclusive="neither" removes both end values.

print("\nMath Marks Between 70 and 85, Ends Excluded:")
print(df[df["Math"].between(70, 85, inclusive="neither")])

# --------------------------------------------------
# 3. Include only the start value
# --------------------------------------------------

print("\nAge From 20 to 22, End Excluded:")
print(df[df["Age"].between(20, 22, inclusive="left")])

# --------------------------------------------------
# 4. Combine between() with another filter
# --------------------------------------------------

selected = df["Math"].between(75, 90) & (df["Age"] <= 21)

print("\nMarks 75 to 90 and Age 21 or Less:")
print(df[selected])
