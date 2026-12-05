import os
import numpy as np
import pandas as pd
import rasterio

stack_path = "data/processed/sentinel2/sentinel2_six_band_stack.tif"
index_folder = "data/processed/sentinel2/indices"

with rasterio.open(stack_path) as src:
    height, width = src.height, src.width

    # Sample pixels at regular intervals to limit memory use
    rows = np.linspace(0, height - 1, 200, dtype=int)
    cols = np.linspace(0, width - 1, 200, dtype=int)

    samples = []

    for row in rows:
        for col in cols:
            values = src.read(
                window=((row, row + 1), (col, col + 1))
            )[:, 0, 0]

            samples.append(values)

data = pd.DataFrame(
    samples,
    columns=["B02", "B03", "B04", "B08", "B11", "B12"]
)

for name in ["ndvi", "ndmi", "ndbi"]:
    with rasterio.open(os.path.join(index_folder, name + ".tif")) as src:
        values = []

        for row in rows:
            for col in cols:
                value = src.read(
                    1,
                    window=((row, row + 1), (col, col + 1))
                )[0, 0]
                values.append(value)

    data[name.upper()] = values

data.replace([np.inf, -np.inf], np.nan, inplace=True)
data.dropna(inplace=True)

output = "data/processed/sentinel2/spectral_samples.csv"
data.to_csv(output, index=False)

print("SPECTRAL SAMPLE DATASET CREATED!")
print("Rows:", len(data))
print("Columns:", len(data.columns))
print("Saved at:", output)
