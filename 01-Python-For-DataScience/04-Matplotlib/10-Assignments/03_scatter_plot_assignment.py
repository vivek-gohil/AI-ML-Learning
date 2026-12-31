import matplotlib.pyplot as plt

# Assignment: inspect the relationship between hours studied and marks.
study_hours = [1, 2, 2.5, 3, 4, 5, 6, 7]
marks = [42, 50, 54, 60, 68, 75, 82, 90]

plt.scatter(study_hours, marks, color="purple", s=80)
plt.title("Study Time and Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.show()
