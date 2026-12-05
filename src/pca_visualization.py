import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

# Load normalized dataset
data = pd.read_csv(
    "data/processed/sentinel2/normalized_samples.csv"
)

# Apply PCA
pca = PCA(n_components=3)
components = pca.fit_transform(data)

pca_data = pd.DataFrame(
    components,
    columns=["PC1", "PC2", "PC3"]
)

# Load cluster labels
clusters = pd.read_csv(
    "data/processed/sentinel2/kmeans_clustered_samples.csv"
)["Cluster"]

pca_data["Cluster"] = clusters

os.makedirs("outputs", exist_ok=True)

# 2D PCA visualization
plt.figure(figsize=(10, 7))

for cluster in sorted(pca_data["Cluster"].unique()):
    subset = pca_data[pca_data["Cluster"] == cluster]

    plt.scatter(
        subset["PC1"],
        subset["PC2"],
        label=f"Cluster {cluster}",
        s=8,
        alpha=0.5
    )

plt.title("PCA 2D Visualization of K-Means Clusters")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()
plt.tight_layout()

plt.savefig(
    "outputs/pca_2d_visualization.png",
    dpi=200
)
plt.close()

# Explained variance visualization
plt.figure(figsize=(8, 5))

plt.bar(
    ["PC1", "PC2", "PC3"],
    pca.explained_variance_ratio_ * 100
)

plt.title("PCA Explained Variance")
plt.xlabel("Principal Components")
plt.ylabel("Variance Explained (%)")

plt.tight_layout()

plt.savefig(
    "outputs/pca_explained_variance.png",
    dpi=200
)
plt.close()

print("PCA VISUALIZATION COMPLETED!")
print("Generated files:")
print("1. pca_2d_visualization.png")
print("2. pca_explained_variance.png")
