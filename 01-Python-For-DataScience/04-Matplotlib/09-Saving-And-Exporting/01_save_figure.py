from pathlib import Path

import matplotlib.pyplot as plt

# savefig writes the current figure beside this training script.
output_file = Path(__file__).with_name("monthly_sales.png")

plt.plot(["Jan", "Feb", "Mar", "Apr"], [120, 145, 160, 190], marker="o")
plt.title("Monthly Sales")
plt.savefig(output_file)
print(f"Saved figure to: {output_file}")
plt.show()
