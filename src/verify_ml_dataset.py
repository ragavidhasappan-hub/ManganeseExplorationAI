import pandas as pd

file = "data/processed/sentinel2/spectral_samples.csv"

data = pd.read_csv(file)

print("=" * 50)
print("MACHINE LEARNING DATASET VERIFICATION")
print("=" * 50)

print("\nDataset shape:")
print(data.shape)

print("\nColumn names:")
print(data.columns.tolist())

print("\nFirst five records:")
print(data.head())

print("\nStatistical summary:")
print(data.describe())

print("\nMissing values:")
print(data.isnull().sum())

print("\nDataset verification completed!")
