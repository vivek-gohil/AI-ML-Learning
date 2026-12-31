import matplotlib.pyplot as plt

# Assignment: show how a student's day is allocated across activities.
activities = ["Study", "Sleep", "Classes", "Leisure", "Other"]
hours = [6, 8, 4, 3, 3]

plt.pie(hours, labels=activities, autopct="%1.1f%%", startangle=90)
plt.title("Daily Time Allocation")
plt.axis("equal")
plt.show()
