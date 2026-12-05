import os
import rasterio
from rasterio.warp import reproject, Resampling

raw = "data/raw/sentinel2"
processed = "data/processed/sentinel2"
os.makedirs(processed, exist_ok=True)

reference = os.path.join(raw, "T45QUE_20261202T045149_B02_10m.jp2")

with rasterio.open(reference) as ref:
    profile = ref.profile.copy()
    width = ref.width
    height = ref.height
    transform = ref.transform
    crs = ref.crs

for band in ["B11", "B12"]:
    source_path = os.path.join(
        raw, f"T45QUE_20261202T045149_{band}_20m.jp2"
    )

    output_path = os.path.join(
        processed, f"T45QUE_20261202T045149_{band}_10m_aligned.tif"
    )

    with rasterio.open(source_path) as src:
        destination = __import__("numpy").zeros(
            (height, width), dtype="float32"
        )

        reproject(
            source=rasterio.band(src, 1),
            destination=destination,
            src_transform=src.transform,
            src_crs=src.crs,
            dst_transform=transform,
            dst_crs=crs,
            resampling=Resampling.bilinear
        )

    profile.update(
        driver="GTiff",
        width=width,
        height=height,
        transform=transform,
        crs=crs,
        dtype="float32",
        count=1
    )

    with rasterio.open(output_path, "w", **profile) as dst:
        dst.write(destination, 1)

    print(f"{band} aligned successfully!")

print("BAND ALIGNMENT COMPLETED!")
