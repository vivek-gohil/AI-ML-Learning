import matplotlib.pyplot as plt

# barh keeps long category names readable by placing bars horizontally.
courses = ["Data Science", "Web Development", "Cyber Security", "Cloud Computing"]
students = [120, 95, 70, 85]

plt.barh(courses, students, color="darkorange")
plt.title("Student Enrollment")
plt.xlabel("Number of Students")
plt.show()
