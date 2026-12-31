import matplotlib.pyplot as plt

# Assignment: chart a student's progress across five tests.
tests = ["Test 1", "Test 2", "Test 3", "Test 4", "Test 5"]
scores = [65, 72, 78, 82, 91]

plt.plot(tests, scores, marker="o", linewidth=2)
plt.title("Student Test Score Progress")
plt.xlabel("Test")
plt.ylabel("Score")
plt.grid(True)
plt.show()
