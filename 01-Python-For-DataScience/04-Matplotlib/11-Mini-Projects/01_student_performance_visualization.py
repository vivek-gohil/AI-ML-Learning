from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Load student marks and summarize performance in a compact dashboard.
data_file = Path(__file__).parents[1] / "data" / "student_performance.csv"
students = pd.read_csv(data_file)
subjects = ["maths", "science", "english"]
students["average"] = students[subjects].mean(axis=1)

figure, axes = plt.subplots(1, 2, figsize=(11, 4))
students.plot(x="student", y=subjects, kind="bar", ax=axes[0])
axes[0].set(title="Subject-wise Marks", ylabel="Marks")
students.plot(
    x="student",
    y="average",
    kind="line",
    marker="o",
    legend=False,
    ax=axes[1],
)
axes[1].axhline(75, color="red", linestyle="--", label="Target")
axes[1].set(title="Student Average", ylabel="Average Marks")
axes[1].legend()
plt.tight_layout()
plt.show()
