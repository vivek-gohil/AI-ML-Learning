import matplotlib.pyplot as plt

# Vertical bars compare quantities across categories.
products = ["Laptop", "Tablet", "Phone", "Monitor"]
units_sold = [45, 30, 70, 25]

plt.bar(products, units_sold, color="steelblue")
plt.title("Units Sold by Product")
plt.xlabel("Product")
plt.ylabel("Units")
plt.show()
