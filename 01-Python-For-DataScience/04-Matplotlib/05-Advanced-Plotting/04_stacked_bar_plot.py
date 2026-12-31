import matplotlib.pyplot as plt

# Stacking bars shows both category totals and component contributions.
quarters = ["Q1", "Q2", "Q3", "Q4"]
basic = [20, 25, 30, 35]
premium = [10, 15, 18, 22]

plt.bar(quarters, basic, label="Basic", color="lightcoral")
plt.bar(quarters, premium, bottom=basic, label="Premium", color="gold")
plt.title("Quarterly Plan Sales")
plt.legend()
plt.show()
