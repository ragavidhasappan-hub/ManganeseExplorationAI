import pandas as pd
import matplotlib.pyplot as plt
import os

input_file = "outputs/cluster_statistics.csv"

data = pd.read_csv(input_file, index_col="Cluster")

os.makedirs("outputs", exist_ok=True)

features = ["B02", "B03", "B04", "B08", "B11", "B12"]

# Plot spectral band comparison
data[features].T.plot(
    kind="bar",
    figsize=(11, 6),
    width=0.8
)

plt.title("Spectral Band Comparison Across Clusters")
plt.xlabel("Sentinel-2 Spectral Bands")
plt.ylabel("Average Reflectance Values")
plt.xticks(rotation=0)
plt.legend(title="Cluster")
plt.tight_layout()

plt.savefig("outputs/cluster_spectral_comparison.png", dpi=200)
plt.close()

# Plot vegetation and moisture indices
indices = ["NDVI", "NDMI", "NDBI"]

data[indices].plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Spectral Index Comparison Across Clusters")
plt.xlabel("Cluster")
plt.ylabel("Average Index Value")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("outputs/cluster_index_comparison.png", dpi=200)
plt.close()

print("CLUSTER COMPARISON GRAPHS CREATED!")
print("1. outputs/cluster_spectral_comparison.png")
print("2. outputs/cluster_index_comparison.png")
