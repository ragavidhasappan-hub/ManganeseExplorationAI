import os
import pandas as pd
import matplotlib.pyplot as plt

# Load clustered dataset
input_file = "data/processed/sentinel2/kmeans_clustered_samples.csv"

data = pd.read_csv(input_file)

# Create output directory
os.makedirs("outputs", exist_ok=True)

print("=" * 55)
print("K-MEANS CLUSTER STATISTICAL ANALYSIS")
print("=" * 55)

# Select spectral features
features = [
    "B02", "B03", "B04",
    "B08", "B11", "B12",
    "NDVI", "NDMI", "NDBI"
]

# Calculate cluster means
cluster_means = data.groupby("Cluster")[features].mean()

print("\nCLUSTER MEAN SPECTRAL VALUES")
print(cluster_means.round(4))

# Calculate cluster sizes
cluster_counts = data["Cluster"].value_counts().sort_index()

print("\nCLUSTER PIXEL DISTRIBUTION")
print(cluster_counts)

# Save statistical results
cluster_means.to_csv(
    "data/processed/sentinel2/cluster_statistics.csv"
)

cluster_counts.to_csv(
    "data/processed/sentinel2/cluster_distribution.csv",
    header=["Pixel_Count"]
)

# Create spectral comparison graph
cluster_means.T.plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Spectral Characteristics of K-Means Clusters")
plt.xlabel("Spectral Features")
plt.ylabel("Mean Reflectance / Index Value")
plt.xticks(rotation=45)
plt.legend(title="Cluster")
plt.tight_layout()

plt.savefig(
    "outputs/cluster_spectral_comparison.png",
    dpi=200
)

plt.close()

print("\nSTATISTICAL ANALYSIS COMPLETED!")
print("\nGenerated files:")
print("1. cluster_statistics.csv")
print("2. cluster_distribution.csv")
print("3. cluster_spectral_comparison.png")
