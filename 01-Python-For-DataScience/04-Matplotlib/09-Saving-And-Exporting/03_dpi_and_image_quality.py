from pathlib import Path

import matplotlib.pyplot as plt

# Higher DPI increases raster output resolution while preserving figure size.
output_file = Path(__file__).with_name("high_resolution_plot.png")

plt.figure(figsize=(6, 4))
plt.plot([1, 2, 3, 4], [10, 15, 14, 22], marker="o")
plt.title("High-Resolution Export")
plt.savefig(output_file, dpi=300, bbox_inches="tight")
print(f"Saved 300 DPI figure to: {output_file}")
plt.show()
