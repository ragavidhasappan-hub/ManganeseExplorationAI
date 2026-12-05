import os
import csv
import numpy as np
import rasterio

folder = "data/processed/sentinel2/indices"
output = "outputs/reports"

os.makedirs(output, exist_ok=True)

rows = []

for name in ["ndvi", "ndmi", "ndbi"]:
    path = os.path.join(folder, name + ".tif")

    with rasterio.open(path) as src:
        data = src.read(1, out_shape=(1, 2000, 2000)).astype("float32")
        if src.nodata is not None:
            data[data == src.nodata] = np.nan

    values = data[np.isfinite(data)]

    rows.append({
        "Index": name.upper(),
        "Minimum": float(np.min(values)),
        "Maximum": float(np.max(values)),
        "Mean": float(np.mean(values)),
        "Standard_Deviation": float(np.std(values))
    })

csv_path = os.path.join(output, "spectral_analysis_summary.csv")

with open(csv_path, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("SPECTRAL ANALYSIS SUMMARY CREATED!")
print("Saved at:", csv_path)
