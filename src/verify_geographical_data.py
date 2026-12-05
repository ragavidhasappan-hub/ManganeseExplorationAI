import os
import rasterio
import pandas as pd

raster_file = (
    "data/processed/sentinel2/"
    "sentinel2_six_band_stack.tif"
)

csv_file = (
    "data/processed/sentinel2/"
    "manganese_prospectivity.csv"
)

print("=" * 55)
print("GEOGRAPHICAL DATA VERIFICATION")
print("=" * 55)

# Inspect satellite raster without loading its pixels
with rasterio.open(raster_file) as src:
    print("\nSATELLITE RASTER INFORMATION")
    print("Width:", src.width)
    print("Height:", src.height)
    print("Bands:", src.count)
    print("CRS:", src.crs)
    print("Resolution:", src.res)
    print("Bounds:", src.bounds)
    print("Data type:", src.dtypes)

# Inspect existing prospectivity CSV
print("\nPROSPECTIVITY DATA INFORMATION")

if os.path.exists(csv_file):
    df = pd.read_csv(csv_file, nrows=5)

    print("Columns:", df.columns.tolist())
    print("First five rows:")
    print(df.to_string(index=False))

    print("\nFile size:",
          round(os.path.getsize(csv_file) / (1024 * 1024), 2),
          "MB")
else:
    print("Prospectivity CSV not found")

print("\nGEOGRAPHICAL DATA VERIFICATION COMPLETED!")
