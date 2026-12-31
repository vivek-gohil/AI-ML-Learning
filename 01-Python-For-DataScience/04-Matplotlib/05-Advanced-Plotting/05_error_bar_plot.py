import matplotlib.pyplot as plt

# Error bars communicate variability around each measured mean.
experiments = ["A", "B", "C", "D"]
mean_values = [12.5, 15.0, 14.0, 17.5]
standard_errors = [1.0, 1.5, 0.8, 1.2]

plt.errorbar(experiments, mean_values, yerr=standard_errors, fmt="o-", capsize=5)
plt.title("Experiment Results with Standard Error")
plt.ylabel("Measured Value")
plt.show()
