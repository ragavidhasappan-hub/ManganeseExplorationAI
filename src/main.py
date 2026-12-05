
from src.config import (
    STUDY_AREA,
    SATELLITE_SOURCE,
    SELECTED_BANDS
)

from src.satellite_processing import read_satellite_band
from src.spectral_analysis import (
    calculate_ndvi,
    calculate_swir_ratio,
    calculate_statistics
)

from src.ml_model import train_model, predict_potential

from src.visualization import (
    display_satellite_image,
    display_potential_map,
    create_location_map
)


def main():
    print("=" * 50)
    print(" MANGANESE EXPLORATION AI PROJECT")
    print("=" * 50)

    print("Study Area:", STUDY_AREA)
    print("Satellite Source:", SATELLITE_SOURCE)
    print("Selected Bands:", SELECTED_BANDS)

    print("\nProject modules loaded successfully!")
    print("Ready for satellite data processing.")


if __name__ == "__main__":
    main()
