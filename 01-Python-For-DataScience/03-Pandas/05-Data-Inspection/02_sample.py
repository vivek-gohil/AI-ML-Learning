import pandas as pd

# Create a sales dataset.
sales = {
    "OrderID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010],
    "City": ["Mumbai", "Delhi", "Pune", "Mumbai", "Chennai", "Delhi", "Pune", "Mumbai", "Chennai", "Delhi"],
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Laptop", "Mouse", "Monitor", "Keyboard", "Mouse", "Laptop"],
    "Amount": [75000, 800, 1500, 12000, 82000, 900, 14000, 1600, 750, 78000]
}

df = pd.DataFrame(sales)

print("Complete Sales Data:")
print(df)

# --------------------------------------------------
# 1. Pick random rows with sample()
# --------------------------------------------------

# sample() returns random rows from the DataFrame.
# n is the number of rows to pick.
# random_state keeps the same random result every time we run the file.
# This makes learning examples easy to repeat.

print("\n3 Random Rows:")
print(df.sample(n=3, random_state=1))

# --------------------------------------------------
# 2. Pick a fraction of the data
# --------------------------------------------------

# frac is a fraction of the total rows.
# 0.3 means about 30 percent of the rows.

print("\n30 Percent Random Rows:")
print(df.sample(frac=0.3, random_state=1))

# --------------------------------------------------
# 3. Sample one column
# --------------------------------------------------

# sample() also works on a Series.

print("\n4 Random Amounts:")
print(df["Amount"].sample(n=4, random_state=2))

# --------------------------------------------------
# 4. Allow the same row more than once
# --------------------------------------------------

# replace=True allows a row to be selected again.
# This is called sampling with replacement.

print("\nSample With Replacement:")
print(df.sample(n=5, replace=True, random_state=3))

# --------------------------------------------------
# 5. Sample columns instead of rows
# --------------------------------------------------

# axis=1 samples columns.
# axis=0, the default, samples rows.

print("\n2 Random Columns:")
print(df.sample(n=2, axis=1, random_state=1))

# --------------------------------------------------
# 6. Why sample() is useful
# --------------------------------------------------

# When a file has thousands of rows, sample() helps us
# look at a small random part of the data.
# head() always shows the start.
# sample() can show rows from anywhere in the data.

print("\nSmall Random Check:")
print(df.sample(n=2, random_state=5))
