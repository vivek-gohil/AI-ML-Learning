from pathlib import Path

import matplotlib.pyplot as plt

# Changing the extension lets Matplotlib select PNG, PDF, or SVG output.
output_folder = Path(__file__).parent
plt.bar(["North", "South", "East", "West"], [45, 62, 54, 70])
plt.title("Regional Sales")

for extension in ("png", "pdf", "svg"):
    output_file = output_folder / f"regional_sales.{extension}"
    plt.savefig(output_file)
    print(f"Exported: {output_file.name}")

plt.show()
