import pandas as pd

# Create names and cities that need cleaning.
employees = {
    "Name": ["  amit sharma ", "RAHUL patel", "priya  nair", "Sneha-Kapur"],
    "City": ["mumbai", "PUNE", " delhi ", "Mumbai"],
    "Email": ["amit@example.com", "rahul@example.com", "priya@example.com", "sneha@example.com"]
}

df = pd.DataFrame(employees)

print("Original Data:")
print(df)

# --------------------------------------------------
# 1. Remove extra spaces and fix letter case
# --------------------------------------------------

df["Name"] = df["Name"].str.strip().str.title()

print("\nCleaned Names:")
print(df["Name"])

# --------------------------------------------------
# 2. Change text case
# --------------------------------------------------

df["City"] = df["City"].str.strip().str.title()

print("\nCleaned Cities:")
print(df["City"])

# --------------------------------------------------
# 3. Replace part of the text
# --------------------------------------------------

df["Name"] = df["Name"].str.replace("-", " ")

print("\nHyphen Replaced With a Space:")
print(df["Name"])

# --------------------------------------------------
# 4. Split text into new columns
# --------------------------------------------------

name_parts = df["Name"].str.split(" ", n=1, expand=True)
df["FirstName"] = name_parts[0]
df["LastName"] = name_parts[1]

print("\nName Split Into Two Columns:")
print(df[["Name", "FirstName", "LastName"]])

# --------------------------------------------------
# 5. Check text length and extract part of it
# --------------------------------------------------

df["EmailDomain"] = df["Email"].str.split("@").str[1]

print("\nEmail Domain:")
print(df[["Email", "EmailDomain"]])

print("\nName Length:")
print(df["Name"].str.len())
