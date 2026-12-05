import os
import pandas as pd
from sklearn.cluster import KMeans

# Input files
input_file = "data/processed/sentinel2/normalized_samples.csv"
original_file = "data/processed/sentinel2/spectral_samples.csv"

# Output folder
output_folder = "data/processed/sentinel2"
os.makedirs(output_folder, exist_ok=True)

# Load datasets
X = pd.read_csv(input_file)
original_data = pd.read_csv(original_file)

print("=" * 50)
print("K-MEANS CLUSTERING")
print("=" * 50)

# Create K-Means model
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# Train model and predict clusters
cluster_labels = kmeans.fit_predict(X)

# Add cluster labels to original dataset
result = original_data.copy()
result["Cluster"] = cluster_labels

# Save clustered dataset
output_file = os.path.join(
    output_folder,
    "kmeans_clustered_samples.csv"
)

result.to_csv(output_file, index=False)

# Display cluster statistics
print("\nCLUSTER DISTRIBUTION")
print("-" * 40)

print(result["Cluster"].value_counts().sort_index())

print("\nTotal samples:", len(result))
print("Number of clusters:", kmeans.n_clusters)
print("Inertia:", round(kmeans.inertia_, 3))

print("\nClustered dataset saved at:")
print(output_file)

print("\nK-MEANS CLUSTERING COMPLETED!")
