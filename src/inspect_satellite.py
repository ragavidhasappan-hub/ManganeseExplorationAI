import os
import glob
import rasterio

folder = "data/raw/sentinel2"

print("SENTINEL-2 BAND INSPECTION")
print("=" * 40)

for file in sorted(glob.glob(os.path.join(folder, "*.jp2"))):
    with rasterio.open(file) as src:
        print("\nBand:", os.path.basename(file))
        print("Dimensions:", src.width, "x", src.height)
        print("Resolution:", src.res)
        print("CRS:", src.crs)
        print("Data type:", src.dtypes[0])
        print("NoData:", src.nodata)

print("\nInspection completed!")
