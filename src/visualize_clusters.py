import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

# Load clustered dataset
input_file = "data/processed/sentinel2/kmeans_clustered_samples.csv"

data = pd.read_csv(input_file)

# Select normalized spectral features
features = [
    "B02", "B03", "B04",
    "B08", "B11", "B12",
    "NDVI", "NDMI", "NDBI"
]

X = data[features]
labels = data["Cluster"]

# Apply PCA to reduce 9 features into 2 dimensions
pca = PCA(n_components=2)
components = pca.fit_transform(X)

# Create visualization dataset
plot_data = pd.DataFrame({
    "PC1": components[:, 0],
    "PC2": components[:, 1],
    "Cluster": labels
})

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Plot clusters
plt.figure(figsize=(10, 7))

for cluster in sorted(plot_data["Cluster"].unique()):
    subset = plot_data[plot_data["Cluster"] == cluster]

    plt.scatter(
        subset["PC1"],
        subset["PC2"],
        label=f"Cluster {cluster}",
        s=8,
        alpha=0.6
    )

plt.title("K-Means Clustering of Sentinel-2 Spectral Data")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    "outputs/kmeans_cluster_visualization.png",
    dpi=200
)

plt.close()

print("=" * 50)
print("K-MEANS CLUSTER VISUALIZATION COMPLETED!")
print("=" * 50)

print("\nExplained variance ratio:")
print(pca.explained_variance_ratio_)

print(
    "\nTotal variance explained:",
    round(sum(pca.explained_variance_ratio_) * 100, 2),
    "%"
)

print("\nGraph saved:")
print("outputs/kmeans_cluster_visualization.png")
