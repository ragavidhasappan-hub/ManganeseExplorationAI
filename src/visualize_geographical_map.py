import pandas as pd
import matplotlib.pyplot as plt
import os

input_file = "data/processed/sentinel2/manganese_prospectivity_coordinates.csv"
output_file = "outputs/manganese_prospectivity_geographical_map.png"

data = pd.read_csv(input_file)

plt.figure(figsize=(12, 8))

colors = {
    "Low": "green",
    "Medium": "orange",
    "High": "red"
}

for priority, color in colors.items():
    subset = data[data["Exploration_Priority"] == priority]

    if not subset.empty:
        plt.scatter(
            subset["Longitude"],
            subset["Latitude"],
            c=color,
            label=priority,
            s=3,
            alpha=0.7
        )

plt.title("AI-Based Manganese Exploration Priority Map")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.legend(title="Exploration Priority")
plt.grid(alpha=0.2)
plt.tight_layout()

os.makedirs("outputs", exist_ok=True)
plt.savefig(output_file, dpi=300)
plt.show()

print("Geographical visualization created successfully!")
print("Saved at:", output_file)
print("Total mapped samples:", len(data))
