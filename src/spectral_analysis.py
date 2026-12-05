import numpy as np


def calculate_ndvi(nir, red):
    """Calculate Normalized Difference Vegetation Index."""
    denominator = nir + red

    return np.divide(
        nir - red,
        denominator,
        out=np.zeros_like(nir, dtype=float),
        where=denominator != 0
    )


def calculate_swir_ratio(swir1, swir2):
    """Calculate a simple SWIR band ratio."""
    return np.divide(
        swir1,
        swir2,
        out=np.zeros_like(swir1, dtype=float),
        where=swir2 != 0
    )


def calculate_statistics(index):
    """Calculate basic statistics for a spectral index."""
    valid = index[np.isfinite(index)]

    if valid.size == 0:
        return None

    return {
        "minimum": float(np.min(valid)),
        "maximum": float(np.max(valid)),
        "mean": float(np.mean(valid))
    }