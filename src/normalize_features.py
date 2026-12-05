import pandas as pd
from sklearn.preprocessing import StandardScaler

input_file = "data/processed/sentinel2/spectral_samples.csv"
output_file = "data/processed/sentinel2/normalized_samples.csv"

# Load dataset
data = pd.read_csv(input_file)

# Select spectral features
features = [
    "B02", "B03", "B04",
    "B08", "B11", "B12",
    "NDVI", "NDMI", "NDBI"
]

X = data[features]

# Normalize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create normalized dataset
normalized_data = pd.DataFrame(
    X_scaled,
    columns=features
)

# Save dataset
normalized_data.to_csv(output_file, index=False)

print("=" * 50)
print("FEATURE NORMALIZATION COMPLETED")
print("=" * 50)

print("Original dataset shape:", X.shape)
print("Normalized dataset shape:", normalized_data.shape)

print("\nNormalized feature statistics:")
print(normalized_data.describe().round(3))

print("\nSaved at:", output_file)
