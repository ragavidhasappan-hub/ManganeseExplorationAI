import os
import pandas as pd
import matplotlib.pyplot as plt

# Load cluster statistics
input_file = "data/processed/sentinel2/cluster_statistics.csv"

data = pd.read_csv(input_file, index_col="Cluster")

print("=" * 55)
print("MANGANESE PROSPECTIVITY ANALYSIS")
print("=" * 55)

# Display cluster spectral characteristics
print("\nCLUSTER SPECTRAL CHARACTERISTICS")
print(data.round(4))

# Calculate preliminary spectral indicators
# These are exploratory indicators, not validated manganese signatures.

results = data.copy()

# Higher B12 and B11 values can be investigated
# alongside other spectral and geological information.
results["SWIR_Mean"] = (
    results["B11"] + results["B12"]
) / 2

# Rank clusters by exploratory SWIR response
results["SWIR_Rank"] = results["SWIR_Mean"].rank(
    ascending=False,
    method="min"
).astype(int)

# Save results
os.makedirs("data/processed/sentinel2", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

output_file = (
    "data/processed/sentinel2/"
    "manganese_prospectivity_results.csv"
)

results.to_csv(output_file)

print("\nPRELIMINARY EXPLORATION RANKING")
print(
    results[
        ["SWIR_Mean", "SWIR_Rank"]
    ].sort_values("SWIR_Rank")
)

# Create comparison graph
results["SWIR_Mean"].plot(
    kind="bar",
    figsize=(9, 6)
)

plt.title("SWIR Spectral Response Across K-Means Clusters")
plt.xlabel("Cluster")
plt.ylabel("Mean SWIR Reflectance")
plt.tight_layout()

plt.savefig(
    "outputs/manganese_prospectivity_comparison.png",
    dpi=200
)

plt.close()

print("\nPROSPECTIVITY ANALYSIS COMPLETED!")

print("\nGenerated files:")
print("1. manganese_prospectivity_results.csv")
print("2. manganese_prospectivity_comparison.png")
