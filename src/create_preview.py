import os
import numpy as np
import rasterio
import matplotlib.pyplot as plt
from rasterio.enums import Resampling

folder = "data/raw/sentinel2"
output_folder = "outputs/maps"
os.makedirs(output_folder, exist_ok=True)

bands = [
    "T45QUE_20261202T045149_B08_10m.jp2",
    "T45QUE_20261202T045149_B04_10m.jp2",
    "T45QUE_20261202T045149_B03_10m.jp2"
]

rgb = []

for band in bands:
    path = os.path.join(folder, band)

    with rasterio.open(path) as src:
        image = src.read(
            1,
            out_shape=(1000, 1000),
            resampling=Resampling.average
        ).astype("float32")

    valid = image[image > 0]
    low, high = np.percentile(valid, [2, 98])

    image = np.clip((image - low) / (high - low), 0, 1)
    rgb.append(image)

composite = np.dstack(rgb)

output_path = os.path.join(output_folder, "sentinel2_false_color.png")
plt.imsave(output_path, composite)

print("False-colour image created successfully!")
print("Saved at:", output_path)
