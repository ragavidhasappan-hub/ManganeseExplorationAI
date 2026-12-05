
import numpy as np


def check_band_quality(band):
    """Check basic quality information for a satellite band."""

    if band is None or band.size == 0:
        print("Error: Band is empty.")
        return False

    valid_pixels = np.isfinite(band)
    valid_count = int(np.sum(valid_pixels))
    invalid_count = int(band.size - valid_count)

    print("Total pixels:", band.size)
    print("Valid pixels:", valid_count)
    print("Invalid pixels:", invalid_count)

    if valid_count == 0:
        print("Error: No valid pixels found.")
        return False

    print("Data quality check completed.")
    return True
