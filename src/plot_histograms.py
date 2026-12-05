import os
import numpy as np
import rasterio
import matplotlib.pyplot as plt

folder = "data/processed/sentinel2/indices"
output = "outputs/maps"

os.makedirs(output, exist_ok=True)

for name in ["ndvi", "ndmi", "ndbi"]:
    path = os.path.join(folder, name + ".tif")

    with rasterio.open(path) as src:
        data = src.read(1, out_shape=(1, 2000, 2000)).astype("float32")
        if src.nodata is not None:
            data[data == src.nodata] = np.nan

    values = data[np.isfinite(data)]

    plt.figure(figsize=(8, 5))
    plt.hist(values, bins=50)
    plt.title(name.upper() + " Value Distribution")
    plt.xlabel("Index Value")
    plt.ylabel("Pixel Count")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(os.path.join(output, name + "_histogram.png"), dpi=150)
    plt.close()

    print(name.upper(), "histogram created successfully!")

print("ALL HISTOGRAMS CREATED!")
