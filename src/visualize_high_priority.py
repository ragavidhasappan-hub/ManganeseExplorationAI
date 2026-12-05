import pandas as pd
import matplotlib.pyplot as plt
import os

input_file = "outputs/high_priority_locations.csv"
output_file = "outputs/high_priority_spatial_distribution.png"

data = pd.read_csv(input_file)

if data.empty:
    raise ValueError("No high-priority locations found.")

plt.figure(figsize=(12, 8))

scatter = plt.scatter(
    data["Longitude"],
    data["Latitude"],
    c=data["Cluster"],
    cmap="viridis",
    s=8,
    alpha=0.75
)

plt.colorbar(scatter, label="K-Means Cluster")

plt.title("Geographical Distribution of High-Priority Anomalies")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.grid(alpha=0.25)
plt.tight_layout()

os.makedirs("outputs", exist_ok=True)
plt.savefig(output_file, dpi=300)
plt.show()

print("=" * 50)
print("HIGH-PRIORITY SPATIAL ANALYSIS")
print("=" * 50)
print("Total high-priority locations:", len(data))
print("Clusters represented:")
print(data["Cluster"].value_counts().sort_index())
print("\nMap saved:", output_file)
print("SPATIAL VISUALIZATION COMPLETED!")
