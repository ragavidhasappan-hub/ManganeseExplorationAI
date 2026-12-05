import os
import numpy as np
import pandas as pd
import rasterio

from rasterio.windows import Window
from rasterio.warp import transform

# Input files
raster_file = (
    "data/processed/sentinel2/"
    "sentinel2_six_band_stack.tif"
)

sample_file = (
    "data/processed/sentinel2/"
    "spectral_samples.csv"
)

prospectivity_file = (
    "data/processed/sentinel2/"
    "manganese_prospectivity.csv"
)

# Output files
output_folder = "outputs"
os.makedirs(output_folder, exist_ok=True)

coordinates_file = (
    "data/processed/sentinel2/"
    "manganese_prospectivity_coordinates.csv"
)

map_file = (
    "outputs/"
    "manganese_prospectivity_sample_points.tif"
)

print("=" * 60)
print("MANGANESE GEOGRAPHICAL PROSPECTIVITY MAPPING")
print("=" * 60)

# Load datasets
samples = pd.read_csv(sample_file)
results = pd.read_csv(prospectivity_file)

# Check dataset dimensions
if len(samples) != 40000 or len(results) != 40000:
    raise ValueError("Expected exactly 40,000 samples.")

# Verify original spectral values and record order
bands = ["B02", "B03", "B04", "B08", "B11", "B12"]

if not np.allclose(
    samples[bands].to_numpy(),
    results[bands].to_numpy(),
    equal_nan=True
):
    raise ValueError(
        "Spectral records do not match. Mapping stopped."
    )

print("\nDataset alignment verified.")

# Reconstruct original sampling positions
with rasterio.open(raster_file) as src:

    height = src.height
    width = src.width

    rows = np.linspace(0, height - 1, 200, dtype=int)
    cols = np.linspace(0, width - 1, 200, dtype=int)

    # Verify selected raster pixels against CSV values
    test_indices = [0, 1, 199, 200, 10000,
                    19999, 20000, 30000, 39998, 39999]

    for idx in test_indices:
        row = rows[idx // 200]
        col = cols[idx % 200]

        raster_values = src.read(
            window=Window(col, row, 1, 1)
        )[:, 0, 0]

        csv_values = samples.loc[idx, bands].to_numpy(
            dtype=np.float64
        )

        if not np.array_equal(
            raster_values.astype(np.float64),
            csv_values
        ):
            raise ValueError(
                f"Raster mismatch at sample {idx}. "
                "Mapping stopped."
            )

    print("Raster sample verification passed.")

    # Reconstruct geographic pixel coordinates
    pixel_rows = np.repeat(rows, 200)
    pixel_cols = np.tile(cols, 200)

    eastings, northings = rasterio.transform.xy(
        src.transform,
        pixel_rows,
        pixel_cols,
        offset="center"
    )

    # Convert projected coordinates to latitude/longitude
    longitudes, latitudes = transform(
        src.crs,
        "EPSG:4326",
        list(eastings),
        list(northings)
    )

    # Assign numerical priority codes
    priority_codes = results[
        "Exploration_Priority"
    ].map({
        "Low": 1,
        "Medium": 2,
        "High": 3
    })

    if priority_codes.isna().any():
        raise ValueError("Unknown exploration priority found.")

    # Create geographical CSV
    geo_data = pd.DataFrame({
        "Sample_Index": np.arange(len(results)),
        "Pixel_Row": pixel_rows,
        "Pixel_Column": pixel_cols,
        "Easting_m": eastings,
        "Northing_m": northings,
        "Longitude": longitudes,
        "Latitude": latitudes,
        "Exploration_Priority":
            results["Exploration_Priority"],
        "Priority_Code": priority_codes,
        "Cluster": results["Cluster"],
        "Anomaly": results["Anomaly"],
        "Anomaly_Status": results["Anomaly_Status"]
    })

    geo_data.to_csv(coordinates_file, index=False)

    # Create sparse, georeferenced priority raster
    map_array = np.full(
        (height, width),
        255,
        dtype=np.uint8
    )

    map_array[
        pixel_rows,
        pixel_cols
    ] = priority_codes.to_numpy(dtype=np.uint8)

    profile = src.profile.copy()

    profile.update(
        driver="GTiff",
        count=1,
        dtype="uint8",
        nodata=255,
        compress="deflate",
        tiled=True,
        blockxsize=256,
        blockysize=256
    )

    with rasterio.open(map_file, "w", **profile) as dst:
        dst.write(map_array, 1)

# Display results
print("\n" + "=" * 60)
print("GEOGRAPHICAL MAPPING COMPLETED")
print("=" * 60)

print("\nTotal geographical samples:", len(geo_data))

print("\nPriority distribution:")
print(geo_data["Exploration_Priority"].value_counts())

print("\nSample geographical coordinates:")
print(geo_data.head(5).to_string(index=False))

print("\nGenerated files:")
print("1.", coordinates_file)
print("2.", map_file)

print("\nMANGANESE GEOGRAPHICAL MAPPING COMPLETED!")
