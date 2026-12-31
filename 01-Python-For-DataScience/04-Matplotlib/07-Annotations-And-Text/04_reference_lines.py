import matplotlib.pyplot as plt

# axhline and axvline add reference levels across the plotting area.
weeks = [1, 2, 3, 4, 5, 6]
defects = [8, 6, 7, 4, 5, 3]

plt.plot(weeks, defects, marker="o")
plt.axhline(5, color="red", linestyle="--", label="Allowed defects")
plt.axvline(4, color="gray", linestyle=":", label="Process change")
plt.title("Defects with Reference Lines")
plt.legend()
plt.show()
