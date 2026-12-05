import os
import numpy as np
import rasterio

input_file = "data/processed/sentinel2/sentinel2_six_band_stack.tif"
output_folder = "data/processed/sentinel2/indices"
os.makedirs(output_folder, exist_ok=True)

with rasterio.open(input_file) as src:
    green = src.read(2).astype("float32")
    red = src.read(3).astype("float32")
    nir = src.read(4).astype("float32")
    swir1 = src.read(5).astype("float32")

    profile = src.profile.copy()

def calculate_index(a, b):
    denominator = a + b
    result = np.full(a.shape, np.nan, dtype="float32")
    np.divide(a - b, denominator, out=result, where=denominator != 0)
    return result

indices = {
    "NDVI": calculate_index(nir, red),
    "NDMI": calculate_index(nir, swir1),
    "NDBI": calculate_index(swir1, nir)
}

profile.update(
    driver="GTiff",
    count=1,
    dtype="float32",
    nodata=-9999,
    compress="deflate"
)

for name, data in indices.items():
    output = os.path.join(output_folder, name.lower() + ".tif")
    data = np.where(np.isfinite(data), data, -9999).astype("float32")

    with rasterio.open(output, "w", **profile) as dst:
        dst.write(data, 1)

    print(name, "calculated successfully!")

print("SPECTRAL INDEX CALCULATION COMPLETED!")
