import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest

input_file = "data/processed/sentinel2/clustered_spectral_data.csv"

output_folder = "outputs"
os.makedirs(output_folder, exist_ok=True)

data = pd.read_csv(input_file)

features = [
    "B02", "B03", "B04",
    "B08", "B11", "B12",
    "NDVI", "NDMI", "NDBI"
]

X = data[features]

# Standardize spectral features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train Isolation Forest
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

model.fit(X_scaled)

# Predict anomalies
data["Anomaly"] = model.predict(X_scaled)

# Convert predictions into readable labels
data["Anomaly_Status"] = data["Anomaly"].map({
    1: "Normal",
    -1: "Anomalous"
})

# Save results
output_file = "data/processed/sentinel2/anomaly_detection_results.csv"
data.to_csv(output_file, index=False)

print("ISOLATION FOREST MODEL COMPLETED!")
print("\nAnomaly distribution:")
print(data["Anomaly_Status"].value_counts())

print("\nSaved at:", output_file)

# Create visualization
plt.figure(figsize=(9, 6))

plt.scatter(
    range(len(data)),
    data["Anomaly"],
    c=data["Anomaly"],
    cmap="coolwarm",
    s=2
)

plt.title("Isolation Forest Anomaly Detection")
plt.xlabel("Pixel Sample")
plt.ylabel("Prediction (1=Normal, -1=Anomaly)")

plt.tight_layout()
plt.savefig("outputs/anomaly_detection.png", dpi=200)
plt.close()

print("\nANOMALY DETECTION GRAPH CREATED!")
