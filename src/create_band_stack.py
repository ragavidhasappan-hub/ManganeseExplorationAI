import os
import numpy as np
import rasterio

raw = "data/raw/sentinel2"
processed = "data/processed/sentinel2"

prefix = "T45QUE_20261202T045149_"

files = [
    os.path.join(raw, prefix + "B02_10m.jp2"),
    os.path.join(raw, prefix + "B03_10m.jp2"),
    os.path.join(raw, prefix + "B04_10m.jp2"),
    os.path.join(raw, prefix + "B08_10m.jp2"),
    os.path.join(processed, prefix + "B11_10m_aligned.tif"),
    os.path.join(processed, prefix + "B12_10m_aligned.tif")
]

output = os.path.join(processed, "sentinel2_six_band_stack.tif")

with rasterio.open(files[0]) as ref:
    profile = ref.profile.copy()
    profile.update(
        driver="GTiff",
        count=6,
        dtype="uint16",
        compress="deflate"
    )

    with rasterio.open(output, "w", **profile) as dst:
        for index, file in enumerate(files, start=1):
            with rasterio.open(file) as src:
                data = src.read(1)
                if data.shape != (ref.height, ref.width):
                    raise ValueError("Band dimensions do not match")
                dst.write(data, index)
                print(f"Band {index} added: {os.path.basename(file)}")

print("\nSIX-BAND DATASET CREATED!")
print(output)
