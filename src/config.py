from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

STUDY_AREA = "Keonjhar, Odisha, India"

RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

SATELLITE_SOURCE = "Sentinel-2"

SELECTED_BANDS = ["B02", "B03", "B04", "B08", "B11", "B12"]

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

print("Project configuration loaded successfully!")
print("Study Area:", STUDY_AREA)
print("Satellite:", SATELLITE_SOURCE)
# Approximate study-area bounding box
WEST = 85.1833
SOUTH = 21.0167
EAST = 86.3667
NORTH = 22.1667

print("Study area coordinates loaded successfully!")