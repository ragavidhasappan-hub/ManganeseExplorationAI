import os
import pandas as pd
import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d import Axes3D

# Load PCA components
pca_data = pd.read_csv(
    "data/processed/sentinel2/pca_components.csv"
)

# Load K-Means cluster labels
clusters = pd.read_csv(
    "data/processed/sentinel2/kmeans_clustered_samples.csv"
)["Cluster"]

pca_data["Cluster"] = clusters

os.makedirs("outputs", exist_ok=True)

# Create 3D figure
fig = plt.figure(figsize=(12, 9))

ax = fig.add_subplot(111, projection="3d")

# Plot each cluster
for cluster in sorted(pca_data["Cluster"].unique()):

    subset = pca_data[
        pca_data["Cluster"] == cluster
    ]

    ax.scatter(
        subset["PC1"],
        subset["PC2"],
        subset["PC3"],
        label=f"Cluster {cluster}",
        s=5,
        alpha=0.5
    )

ax.set_title("3D PCA Visualization of K-Means Clusters")

ax.set_xlabel("Principal Component 1")
ax.set_ylabel("Principal Component 2")
ax.set_zlabel("Principal Component 3")

ax.legend()

plt.tight_layout()

plt.savefig(
    "outputs/pca_3d_visualization.png",
    dpi=200
)

plt.close()

print("=" * 50)
print("3D PCA VISUALIZATION COMPLETED!")
print("=" * 50)

print("Total samples:", len(pca_data))
print("Number of clusters:", clusters.nunique())

print("\nGenerated file:")
print("outputs/pca_3d_visualization.png")
