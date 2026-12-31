import matplotlib.pyplot as plt

# Assignment: compare sales for five products.
products = ["A", "B", "C", "D", "E"]
sales = [80, 110, 95, 140, 125]

plt.bar(products, sales, color="teal")
plt.title("Product Sales")
plt.xlabel("Product")
plt.ylabel("Units Sold")
plt.show()
