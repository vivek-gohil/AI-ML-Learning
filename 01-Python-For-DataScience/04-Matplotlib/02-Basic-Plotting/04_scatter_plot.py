import matplotlib.pyplot as plt

# A scatter plot reveals the relationship between two numeric variables.
study_hours = [1, 2, 3, 4, 5, 6, 7]
exam_scores = [45, 52, 58, 64, 72, 81, 88]

plt.scatter(study_hours, exam_scores, color="green", s=70)
plt.title("Study Hours vs Exam Score")
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.show()
