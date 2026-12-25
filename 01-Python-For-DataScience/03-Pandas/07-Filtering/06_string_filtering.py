import pandas as pd

# Create a product dataset.
products = {
    "Product": ["Laptop", "laptop bag", "Wireless Mouse", "Monitor", "USB Cable", "wireless keyboard"],
    "Category": ["Electronics", "Accessories", "Electronics", "Electronics", "Accessories", "Electronics"]
}

df = pd.DataFrame(products)

print("Product Data:")
print(df)

# --------------------------------------------------
# 1. Find text that contains a word
# --------------------------------------------------

# str.contains() checks part of the text.
# case=False ignores capital and small letters.
# na=False treats missing text as not a match.

print("\nProducts Containing 'laptop':")
print(df[df["Product"].str.contains("laptop", case=False, na=False)])

# --------------------------------------------------
# 2. Find text that starts with a value
# --------------------------------------------------

print("\nProducts Starting With 'Wireless':")
print(df[df["Product"].str.startswith("Wireless", na=False)])

# --------------------------------------------------
# 3. Find text that ends with a value
# --------------------------------------------------

print("\nProducts Ending With 'Cable':")
print(df[df["Product"].str.endswith("Cable", na=False)])

# --------------------------------------------------
# 4. Filter one category and one text pattern
# --------------------------------------------------

selected = (
    (df["Category"] == "Electronics")
    & df["Product"].str.contains("wireless", case=False, na=False)
)

print("\nWireless Electronics:")
print(df[selected])

# --------------------------------------------------
# 5. Exact match is different from contains
# --------------------------------------------------

# == checks the full value.
# contains() checks whether the text appears anywhere.

print("\nExact Product Name 'Laptop':")
print(df[df["Product"] == "Laptop"])
