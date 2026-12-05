import pandas as pd
import os

folder = "data/processed/sentinel2"

files = [
    "spectral_samples.csv",
    "normalized_samples.csv",
    "kmeans_clustered_samples.csv",
    "clustered_spectral_data.csv",
    "anomaly_detection_results.csv",
    "manganese_prospectivity.csv"
]

for filename in files:
    path = os.path.join(folder, filename)

    print("\n" + "=" * 50)
    print(filename)

    if os.path.exists(path):
        df = pd.read_csv(path)

        print("Rows:", len(df))
        print("Columns:", df.columns.tolist())
        print("\nFirst row:")
        print(df.head(1).to_string(index=False))
    else:
        print("FILE NOT FOUND")
