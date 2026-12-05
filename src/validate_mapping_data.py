import pandas as pd
import rasterio
import os

raster_file = (
    "data/processed/sentinel2/"
    "sentinel2_six_band_stack.tif"
)

csv_file = (
    "data/processed/sentinel2/"
    "manganese_prospectivity.csv"
)

print("=" * 55)
print("MANGANESE GEOGRAPHICAL DATA VALIDATION")
print("=" * 55)

print("\nChecking files...")

print("Raster exists:", os.path.exists(raster_file))
print("CSV exists:", os.path.exists(csv_file))

df = pd.read_csv(csv_file)

with rasterio.open(raster_file) as src:
    width = src.width
    height = src.height
    total_pixels = width * height

    print("\nSATELLITE RASTER INFORMATION")
    print("Width:", width)
    print("Height:", height)
    print("Bands:", src.count)
    print("CRS:", src.crs)
    print("Resolution:", src.res)
    print("Total pixels:", total_pixels)

print("\nPROSPECTIVITY CSV INFORMATION")
print("CSV records:", len(df))
print("Columns:", df.columns.tolist())

print("\nEXPLORATION PRIORITY DISTRIBUTION")
print(df["Exploration_Priority"].value_counts())

print("\nANOMALY STATUS DISTRIBUTION")
print(df["Anomaly_Status"].value_counts())

print("\nPIXEL VALIDATION")
print("Raster pixels:", total_pixels)
print("CSV records:", len(df))
print("Difference:", total_pixels - len(df))

print("\nVALIDATION COMPLETED!")
