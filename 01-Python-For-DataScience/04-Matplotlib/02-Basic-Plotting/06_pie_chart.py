import matplotlib.pyplot as plt

# A pie chart displays each category's share of a total.
channels = ["Direct", "Search", "Social", "Email"]
visits = [35, 30, 20, 15]

plt.pie(visits, labels=channels, autopct="%1.1f%%", startangle=90)
plt.title("Website Traffic Sources")
plt.axis("equal")
plt.show()
