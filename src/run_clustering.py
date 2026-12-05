import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

input_file = "data/processed/sentinel2/spectral_samples.csv"
output_folder = "outputs"

os.makedirs(output_folder, exist_ok=True)

data = pd.read_csv(input_file)

features = ["B02", "B03", "B04", "B08", "B11", "B12",
            "NDVI", "NDMI", "NDBI"]

X = data[features]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = KMeans(n_clusters=4, random_state=42, n_init=10)

data["Cluster"] = model.fit_predict(X_scaled)

output_file = "data/processed/sentinel2/clustered_spectral_data.csv"
data.to_csv(output_file, index=False)

print("K-MEANS CLUSTERING COMPLETED!")
print("\nPixels in each cluster:")
print(data["Cluster"].value_counts().sort_index())

print("\nSaved at:", output_file)

plt.figure(figsize=(8, 5))
data["Cluster"].value_counts().sort_index().plot(kind="bar")
plt.title("Spectral Pixel Clusters")
plt.xlabel("Cluster")
plt.ylabel("Number of Pixels")
plt.tight_layout()
plt.savefig("outputs/spectral_clusters.png", dpi=150)
plt.close()

print("CLUSTER GRAPH CREATED!")
