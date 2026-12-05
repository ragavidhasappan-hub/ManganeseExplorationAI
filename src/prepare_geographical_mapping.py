import os
import pandas as pd
import rasterio

print("=" * 55)
print("MANGANESE GEOGRAPHICAL MAPPING")
print("=" * 55)

raster_file = (
    "data/processed/sentinel2/"
    "sentinel2_six_band.tif"
)

csv_file = (
    "data/processed/"
    "manganese_prospectivity.csv"
)

print("Checking input files...")

print("Raster exists:", os.path.exists(raster_file))
print("CSV exists:", os.path.exists(csv_file))

if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)

    print("\nCSV dimensions:", df.shape)
    print("\nExploration priority distribution:")
    print(df["Exploration_Priority"].value_counts())

if os.path.exists(raster_file):
    with rasterio.open(raster_file) as src:
        print("\nRaster dimensions:")
        print(src.width, "x", src.height)

        print("CRS:", src.crs)
        print("Bounds:", src.bounds)

print("\nINPUT CHECK COMPLETED!")
