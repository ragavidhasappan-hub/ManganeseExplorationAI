import os
import numpy as np
import rasterio

folder = "data/processed/sentinel2/indices"

print("SPECTRAL INDEX STATISTICS")
print("=" * 45)

for name in ["ndvi", "ndmi", "ndbi"]:
    path = os.path.join(folder, name + ".tif")

    with rasterio.open(path) as src:
        data = src.read(1).astype("float32")
        if src.nodata is not None:
            data[data == src.nodata] = np.nan

    valid = data[np.isfinite(data)]

    print("\n", name.upper())
    print("Minimum:", np.min(valid))
    print("Maximum:", np.max(valid))
    print("Mean:", np.mean(valid))
    print("Standard deviation:", np.std(valid))

print("\nSTATISTICAL ANALYSIS COMPLETED!")
