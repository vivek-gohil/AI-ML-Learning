import pandas as pd

# Create customer text that needs cleaning.
customers = pd.DataFrame({
    "Customer": ["  amit sharma ", "RAHUL PATEL", "priya nair", "sneha kapur"],
    "City": ["mumbai", "pune", "delhi", "mumbai"],
    "Phone": ["+91-90000-11111", "+91-90000-22222", "+91-90000-33333", "+91-90000-44444"],
    "Note": ["Paid: Yes", "Paid: No", "Paid: Yes", "Paid: No"]
})

print("Customer Data:")
print(customers)

# --------------------------------------------------
# 1. Clean spaces and letter case
# --------------------------------------------------

customers["Customer"] = customers["Customer"].str.strip().str.title()
customers["City"] = customers["City"].str.upper()

print("\nCleaned Customer and City:")
print(customers[["Customer", "City"]])

# --------------------------------------------------
# 2. Check whether text contains a value
# --------------------------------------------------

print("\nNotes That Contain 'Yes':")
print(customers[customers["Note"].str.contains("Yes")])

# --------------------------------------------------
# 3. Replace and remove characters
# --------------------------------------------------

customers["Phone"] = customers["Phone"].str.replace("-", "", regex=False)

print("\nPhone Numbers Without Hyphens:")
print(customers["Phone"])

# --------------------------------------------------
# 4. Extract part of the text
# --------------------------------------------------

# split() breaks text into pieces.
# str[1] takes the second piece.

customers["PaymentStatus"] = customers["Note"].str.split(": ").str[1]

print("\nPayment Status Extracted:")
print(customers[["Note", "PaymentStatus"]])

# --------------------------------------------------
# 5. Join text from two columns
# --------------------------------------------------

customers["Label"] = customers["Customer"].str.cat(customers["City"], sep=" - ")

print("\nCustomer Label:")
print(customers["Label"])
