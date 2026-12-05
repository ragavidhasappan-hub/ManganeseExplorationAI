
import numpy as np
import rasterio


def normalize_band(band):
    """Normalize satellite band values between 0 and 1."""
    band = band.astype(np.float32)

    minimum = np.nanmin(band)
    maximum = np.nanmax(band)

    if maximum == minimum:
        return np.zeros_like(band)

    return (band - minimum) / (maximum - minimum)


def clean_band(band):
    """Replace invalid pixel values with zero."""
    return np.nan_to_num(
        band,
        nan=0.0,
        posinf=0.0,
        neginf=0.0
    )


def preprocess_satellite_band(file_path):
    """Read and preprocess one satellite band."""

    with rasterio.open(file_path) as dataset:
        band = dataset.read(1).astype(np.float32)
        profile = dataset.profile

    band = clean_band(band)
    band = normalize_band(band)

    print("Band preprocessing completed!")
    print("Dimensions:", band.shape)

    return band, profile
