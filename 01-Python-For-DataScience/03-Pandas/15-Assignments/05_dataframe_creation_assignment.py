# Scenario: Product Inventory Management

# Create a dataset containing these products:
# Product ID	Product Name	Category	Price	Stock
# 201	Laptop	Electronics	55000	10
# 202	Mobile	Electronics	25000	20
# 203	Chair	Furniture	5000	15
# 204	Table	Furniture	8000	8
# 205	Keyboard	Accessories	1500	30
# Requirements
# 1. Create a DataFrame using a dictionary of lists.
# 2. Create the same DataFrame using a list of dictionaries.
# 3. Create the same DataFrame using a list of lists.
# 4. Create the same DataFrame using a list of tuples.
# 5. Create two Series: Product Name and Price, using Product ID as the index.
# 6. Create a DataFrame using those two Series.
# 7. Create a list of dictionaries where one product has no Stock value. Convert it into a DataFrame.
# 8. Display the first three records using head().
# 9. Display the last two records using tail().
# Rules:
# - Use Pandas only.
# - Do not use NumPy.
# - Do not use CSV files.
# - Add comments for every creation method.
# - Keep the product data consistent across the first four methods.

import pandas as pd

# Store column labels once so they can be reused consistently.
PRODUCT_ID_COLUMN = "Product ID"
PRODUCT_NAME_COLUMN = "Product Name"
CATEGORY_COLUMN = "Category"
PRICE_COLUMN = "Price"
STOCK_COLUMN = "Stock"

# Create the product DataFrame from a dictionary of column lists.
products_from_dict_of_lists = pd.DataFrame(
    {
        PRODUCT_ID_COLUMN: [201, 202, 203, 204, 205],
        PRODUCT_NAME_COLUMN: ["Laptop", "Mobile", "Chair", "Table", "Keyboard"],
        CATEGORY_COLUMN: ["Electronics", "Electronics", "Furniture", "Furniture", "Accessories"],
        PRICE_COLUMN: [55000, 25000, 5000, 8000, 1500],
        STOCK_COLUMN: [10, 20, 15, 8, 30],
    }
)

# Create matching row dictionaries so each dictionary describes one product.
product_records = [
    {PRODUCT_ID_COLUMN: 201, PRODUCT_NAME_COLUMN: "Laptop", CATEGORY_COLUMN: "Electronics", PRICE_COLUMN: 55000, STOCK_COLUMN: 10},
    {PRODUCT_ID_COLUMN: 202, PRODUCT_NAME_COLUMN: "Mobile", CATEGORY_COLUMN: "Electronics", PRICE_COLUMN: 25000, STOCK_COLUMN: 20},
    {PRODUCT_ID_COLUMN: 203, PRODUCT_NAME_COLUMN: "Chair", CATEGORY_COLUMN: "Furniture", PRICE_COLUMN: 5000, STOCK_COLUMN: 15},
    {PRODUCT_ID_COLUMN: 204, PRODUCT_NAME_COLUMN: "Table", CATEGORY_COLUMN: "Furniture", PRICE_COLUMN: 8000, STOCK_COLUMN: 8},
    {PRODUCT_ID_COLUMN: 205, PRODUCT_NAME_COLUMN: "Keyboard", CATEGORY_COLUMN: "Accessories", PRICE_COLUMN: 1500, STOCK_COLUMN: 30},
]

# Build the same product DataFrame from the list of row dictionaries.
products_from_list_of_dicts = pd.DataFrame(product_records)

# Store each product as a list in the same column order.
product_rows_as_lists = [
    [201, "Laptop", "Electronics", 55000, 10],
    [202, "Mobile", "Electronics", 25000, 20],
    [203, "Chair", "Furniture", 5000, 15],
    [204, "Table", "Furniture", 8000, 8],
    [205, "Keyboard", "Accessories", 1500, 30],
]

# Build the same product DataFrame from the list of lists and column labels.
products_from_list_of_lists = pd.DataFrame(
    product_rows_as_lists,
    columns=[PRODUCT_ID_COLUMN, PRODUCT_NAME_COLUMN, CATEGORY_COLUMN, PRICE_COLUMN, STOCK_COLUMN],
)

# Store each product as a tuple in the same column order.
product_rows_as_tuples = [
    (201, "Laptop", "Electronics", 55000, 10),
    (202, "Mobile", "Electronics", 25000, 20),
    (203, "Chair", "Furniture", 5000, 15),
    (204, "Table", "Furniture", 8000, 8),
    (205, "Keyboard", "Accessories", 1500, 30),
]

# Build the same product DataFrame from the list of tuples and column labels.
products_from_list_of_tuples = pd.DataFrame(
    product_rows_as_tuples,
    columns=[PRODUCT_ID_COLUMN, PRODUCT_NAME_COLUMN, CATEGORY_COLUMN, PRICE_COLUMN, STOCK_COLUMN],
)

# Create a Product Name Series indexed by the product IDs.
product_names = pd.Series(
    ["Laptop", "Mobile", "Chair", "Table", "Keyboard"],
    index=[201, 202, 203, 204, 205],
    name=PRODUCT_NAME_COLUMN,
)

# Create a Price Series with the same product ID index.
product_prices = pd.Series(
    [55000, 25000, 5000, 8000, 1500],
    index=[201, 202, 203, 204, 205],
    name=PRICE_COLUMN,
)

# Combine the two Series into a DataFrame, matching rows by product ID.
product_name_and_price = pd.DataFrame(
    {PRODUCT_NAME_COLUMN: product_names, PRICE_COLUMN: product_prices}
)
product_name_and_price.index.name = PRODUCT_ID_COLUMN

# Create product dictionaries where the Table record deliberately omits Stock.
products_with_missing_stock_records = [
    {PRODUCT_ID_COLUMN: 201, PRODUCT_NAME_COLUMN: "Laptop", CATEGORY_COLUMN: "Electronics", PRICE_COLUMN: 55000, STOCK_COLUMN: 10},
    {PRODUCT_ID_COLUMN: 202, PRODUCT_NAME_COLUMN: "Mobile", CATEGORY_COLUMN: "Electronics", PRICE_COLUMN: 25000, STOCK_COLUMN: 20},
    {PRODUCT_ID_COLUMN: 203, PRODUCT_NAME_COLUMN: "Chair", CATEGORY_COLUMN: "Furniture", PRICE_COLUMN: 5000, STOCK_COLUMN: 15},
    {PRODUCT_ID_COLUMN: 204, PRODUCT_NAME_COLUMN: "Table", CATEGORY_COLUMN: "Furniture", PRICE_COLUMN: 8000},
    {PRODUCT_ID_COLUMN: 205, PRODUCT_NAME_COLUMN: "Keyboard", CATEGORY_COLUMN: "Accessories", PRICE_COLUMN: 1500, STOCK_COLUMN: 30},
]

# Convert the records with a missing Stock key into a DataFrame (Pandas fills it with NaN).
products_with_missing_stock = pd.DataFrame(products_with_missing_stock_records)

# Display the DataFrame created from the dictionary of lists.
print("Products from a dictionary of lists:")
print(products_from_dict_of_lists)

# Display the DataFrame created from the list of dictionaries.
print("\nProducts from a list of dictionaries:")
print(products_from_list_of_dicts)

# Display the DataFrame created from the list of lists.
print("\nProducts from a list of lists:")
print(products_from_list_of_lists)

# Display the DataFrame created from the list of tuples.
print("\nProducts from a list of tuples:")
print(products_from_list_of_tuples)

# Display the DataFrame made from the Product Name and Price Series.
print("\nProduct names and prices indexed by Product ID:")
print(product_name_and_price)

# Display the DataFrame that contains a product with a missing Stock value.
print("\nProducts with one missing Stock value:")
print(products_with_missing_stock)

# Display the first three product records with head().
print("\nFirst three products:")
print(products_from_dict_of_lists.head(3))

# Display the last two product records with tail().
print("\nLast two products:")
print(products_from_dict_of_lists.tail(2))
