
import rasterio
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def read_satellite_band(file_path):
    """
    Read a Sentinel-2 satellite band.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        print("Satellite band file not found:", file_path)
        return None

    with rasterio.open(file_path) as dataset:
        band = dataset.read(1)
        profile = dataset.profile

    print("Satellite band loaded successfully!")
    print("Image dimensions:", band.shape)
    print("Coordinate system:", profile["crs"])

    return band, profile


def display_band(band, title="Satellite Band"):
    plt.figure(figsize=(8, 6))
    plt.imshow(band, cmap="gray")
    plt.title(title)
    plt.colorbar(label="Pixel Value")
    plt.show()
