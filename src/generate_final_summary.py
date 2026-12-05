import pandas as pd
import os

output_folder = "outputs"
os.makedirs(output_folder, exist_ok=True)

prospectivity_file = (
    "data/processed/sentinel2/manganese_prospectivity.csv"
)
coordinates_file = (
    "data/processed/sentinel2/manganese_prospectivity_coordinates.csv"
)
evaluation_file = "outputs/model_evaluation_results.csv"

prospectivity = pd.read_csv(prospectivity_file)
coordinates = pd.read_csv(coordinates_file)
evaluation = pd.read_csv(evaluation_file)

priority_counts = (
    prospectivity["Exploration_Priority"]
    .value_counts()
)

report = []

report.append("=" * 65)
report.append("AI-BASED MANGANESE EXPLORATION PROJECT")
report.append("CONSOLIDATED RESULTS SUMMARY")
report.append("=" * 65)

report.append("\n1. DATASET INFORMATION")
report.append(f"Total samples: {len(prospectivity)}")
report.append("Satellite data: Sentinel-2")
report.append("Spectral bands: B02, B03, B04, B08, B11, B12")
report.append("Coordinate reference system: EPSG:32645")
report.append("Pixel resolution: 10 metres")

report.append("\n2. MACHINE LEARNING METHODS")
report.append("K-Means Clustering")
report.append("Principal Component Analysis (PCA)")
report.append("Isolation Forest Anomaly Detection")

report.append("\n3. EXPLORATION PRIORITY DISTRIBUTION")

for priority in ["High", "Medium", "Low"]:
    count = int(priority_counts.get(priority, 0))
    percentage = count / len(prospectivity) * 100

    report.append(
        f"{priority}: {count} samples ({percentage:.2f}%)"
    )

report.append("\n4. MODEL EVALUATION")

for _, row in evaluation.iterrows():
    report.append(f"{row['Metric']}: {row['Value']}")

report.append("\n5. GEOGRAPHICAL INFORMATION")
report.append(f"Mapped coordinates: {len(coordinates)}")
report.append(
    f"Longitude range: {coordinates['Longitude'].min():.6f} "
    f"to {coordinates['Longitude'].max():.6f}"
)
report.append(
    f"Latitude range: {coordinates['Latitude'].min():.6f} "
    f"to {coordinates['Latitude'].max():.6f}"
)

report.append("\n6. GENERATED PROJECT OUTPUTS")

files = [
    "outputs/manganese_prospectivity.png",
    "outputs/manganese_prospectivity_comparison.png",
    "outputs/manganese_prospectivity_sample_points.tif",
    "outputs/model_evaluation_results.csv",
    "outputs/model_evaluation_chart.png",
    "outputs/geographical_priority_summary.csv",
    "outputs/high_priority_locations.csv",
    "outputs/manganese_prospectivity_geographical_map.png",
    "outputs/high_priority_spatial_distribution.png"
]

for file in files:
    status = "Available" if os.path.exists(file) else "Not found"
    report.append(f"{file}: {status}")

report.append("\n7. PROJECT LIMITATIONS")
report.append(
    "Exploration priorities are preliminary spectral and anomaly "
    "indicators, not confirmed manganese deposits."
)
report.append(
    "Independent geological data, field surveys and laboratory "
    "validation are required."
)
report.append(
    "The anomaly proportion reflects the configured Isolation Forest "
    "contamination parameter."
)
report.append(
    "The geographical sample map represents sampled pixels, not "
    "a complete classification of every raster pixel."
)

report.append("\n" + "=" * 65)
report.append("CONSOLIDATED RESULTS SUMMARY COMPLETED")
report.append("=" * 65)

output_file = "outputs/final_project_results.txt"

with open(output_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("\n".join(report))
print("\nReport saved:", output_file)

