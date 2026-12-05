import os
import pandas as pd
from sklearn.decomposition import PCA

# Load normalized dataset
input_file = "data/processed/sentinel2/normalized_samples.csv"

data = pd.read_csv(input_file)

print("=" * 55)
print("PRINCIPAL COMPONENT ANALYSIS")
print("=" * 55)

# Apply PCA
pca = PCA(n_components=3)

components = pca.fit_transform(data)

# Create PCA dataset
pca_data = pd.DataFrame(
    components,
    columns=["PC1", "PC2", "PC3"]
)

# Create output folder
os.makedirs("data/processed/sentinel2", exist_ok=True)

# Save PCA results
output_file = "data/processed/sentinel2/pca_components.csv"

pca_data.to_csv(output_file, index=False)

# Display explained variance
print("\nEXPLAINED VARIANCE RATIO")

for i, variance in enumerate(
    pca.explained_variance_ratio_, start=1
):
    print(f"PC{i}: {variance * 100:.2f}%")

total_variance = sum(pca.explained_variance_ratio_)

print("\nTotal variance retained:")
print(f"{total_variance * 100:.2f}%")

print("\nPCA dataset shape:", pca_data.shape)

print("\nSaved at:", output_file)

print("\nPCA ANALYSIS COMPLETED!")
