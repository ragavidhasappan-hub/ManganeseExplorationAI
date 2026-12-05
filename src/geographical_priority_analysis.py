import pandas as pd
import os

input_file = "data/processed/sentinel2/manganese_prospectivity_coordinates.csv"

output_folder = "outputs"
os.makedirs(output_folder, exist_ok=True)

data = pd.read_csv(input_file)

print("=" * 55)
print("MANGANESE GEOGRAPHICAL PRIORITY ANALYSIS")
print("=" * 55)

# Priority distribution
summary = data["Exploration_Priority"].value_counts().rename_axis(
    "Priority"
).reset_index(name="Sample_Count")

summary["Percentage"] = (
    summary["Sample_Count"] / len(data) * 100
).round(2)

print("\n1. PRIORITY DISTRIBUTION")
print(summary.to_string(index=False))

# High-priority locations
high_priority = data[
    data["Exploration_Priority"] == "High"
].copy()

print("\n2. HIGH-PRIORITY LOCATION DETAILS")
print("Total high-priority samples:", len(high_priority))

print(
    high_priority[
        ["Sample_Index", "Longitude", "Latitude", "Cluster", "Anomaly"]
    ].head(10).to_string(index=False)
)

# Geographical extent
print("\n3. GEOGRAPHICAL EXTENT")
print("Minimum longitude:", data["Longitude"].min())
print("Maximum longitude:", data["Longitude"].max())
print("Minimum latitude:", data["Latitude"].min())
print("Maximum latitude:", data["Latitude"].max())

# Save outputs
summary.to_csv(
    os.path.join(output_folder, "geographical_priority_summary.csv"),
    index=False
)

high_priority.to_csv(
    os.path.join(output_folder, "high_priority_locations.csv"),
    index=False
)

print("\n4. GENERATED FILES")
print("outputs/geographical_priority_summary.csv")
print("outputs/high_priority_locations.csv")

print("\nGEOGRAPHICAL PRIORITY ANALYSIS COMPLETED!")
