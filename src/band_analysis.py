
import numpy as np


def calculate_ndvi(red, nir):
    """Calculate vegetation index using Red and NIR bands."""
    denominator = nir + red

    return np.divide(
        nir - red,
        denominator,
        out=np.zeros_like(nir, dtype=np.float32),
        where=denominator != 0
    )


def calculate_ndbi(swir, nir):
    """Calculate built-up index using SWIR and NIR bands."""
    denominator = swir + nir

    return np.divide(
        swir - nir,
        denominator,
        out=np.zeros_like(nir, dtype=np.float32),
        where=denominator != 0
    )


def calculate_band_statistics(band):
    """Calculate basic statistics for a satellite band."""
    valid = band[np.isfinite(band)]

    if valid.size == 0:
        return None

    return {
        "minimum": float(np.min(valid)),
        "maximum": float(np.max(valid)),
        "mean": float(np.mean(valid))
    }
