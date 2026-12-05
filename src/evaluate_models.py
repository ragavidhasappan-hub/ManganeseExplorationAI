import pandas as pd
import numpy as np

from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)

features = pd.read_csv(
    "data/processed/sentinel2/normalized_samples.csv"
)

results = pd.read_csv(
    "data/processed/sentinel2/anomaly_detection_results.csv"
)

columns = [
    "B02", "B03", "B04", "B08",
    "B11", "B12", "NDVI", "NDMI", "NDBI"
]

X = features[columns].to_numpy()
clusters = results["Cluster"].to_numpy()
anomalies = results["Anomaly"].to_numpy()

print("=" * 55)
print("AI/ML MODEL EVALUATION")
print("=" * 55)

print("\nTotal samples:", len(X))
print("Number of clusters:", len(np.unique(clusters)))

print("\n1. K-MEANS EVALUATION")

silhouette = silhouette_score(
    X, clusters, sample_size=5000, random_state=42
)

db_index = davies_bouldin_score(X, clusters)
ch_index = calinski_harabasz_score(X, clusters)

print("Silhouette Score:", round(silhouette, 4))
print("Davies-Bouldin Index:", round(db_index, 4))
print("Calinski-Harabasz Index:", round(ch_index, 4))

print("\n2. CLUSTER DISTRIBUTION")
print(pd.Series(clusters).value_counts().sort_index())

print("\n3. ISOLATION FOREST EVALUATION")

normal = int((anomalies == 1).sum())
abnormal = int((anomalies == -1).sum())

print("Normal samples:", normal)
print("Anomalous samples:", abnormal)
print("Anomaly percentage:", round(abnormal / len(anomalies) * 100, 2))

evaluation = pd.DataFrame({
    "Metric": [
        "Silhouette Score",
        "Davies-Bouldin Index",
        "Calinski-Harabasz Index",
        "Normal Samples",
        "Anomalous Samples",
        "Anomaly Percentage"
    ],
    "Value": [
        silhouette, db_index, ch_index,
        normal, abnormal,
        round(abnormal / len(anomalies) * 100, 2)
    ]
})

evaluation.to_csv(
    "outputs/model_evaluation_results.csv",
    index=False
)

print("\nSaved: outputs/model_evaluation_results.csv")
print("\nMODEL EVALUATION COMPLETED!")
