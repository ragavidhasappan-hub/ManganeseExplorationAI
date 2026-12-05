import os
import pandas as pd
import matplotlib.pyplot as plt

input_file = "data/processed/sentinel2/anomaly_detection_results.csv"

os.makedirs("outputs", exist_ok=True)

data = pd.read_csv(input_file)

# Assign preliminary exploration priority
def assign_priority(row):
    if row["Anomaly"] == -1:
        return "High"
    elif row["Cluster"] in [1, 3]:
        return "Medium"
    else:
        return "Low"

data["Exploration_Priority"] = data.apply(
    assign_priority, axis=1
)

# Count priority categories
priority_counts = data["Exploration_Priority"].value_counts()

print("PRELIMINARY EXPLORATION PRIORITY")
print("=" * 45)
print(priority_counts)

# Save dataset
output_file = "data/processed/sentinel2/manganese_prospectivity.csv"

data.to_csv(output_file, index=False)

print("\nSaved at:", output_file)

# Create graph
priority_counts.reindex(
    ["High", "Medium", "Low"], fill_value=0
).plot(kind="bar", figsize=(8, 5))

plt.title("Preliminary Mineral Exploration Priority")
plt.xlabel("Exploration Priority")
plt.ylabel("Number of Pixels")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("outputs/manganese_prospectivity.png", dpi=200)
plt.close()

print("\nPROSPECTIVITY GRAPH CREATED!")
