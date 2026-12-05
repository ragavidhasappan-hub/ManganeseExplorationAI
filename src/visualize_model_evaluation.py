import pandas as pd
import matplotlib.pyplot as plt
import os

input_file = "outputs/model_evaluation_results.csv"
output_file = "outputs/model_evaluation_chart.png"

data = pd.read_csv(input_file)

print("MODEL EVALUATION RESULTS")
print(data.to_string(index=False))

# Select clustering metrics for visualization
metrics = data[
    data["Metric"].isin([
        "Silhouette Score",
        "Davies-Bouldin Index",
        "Calinski-Harabasz Index"
    ])
]

plt.figure(figsize=(10, 6))
plt.bar(metrics["Metric"], metrics["Value"])

plt.title("AI/ML Model Evaluation Metrics")
plt.xlabel("Evaluation Metrics")
plt.ylabel("Metric Value")
plt.xticks(rotation=15)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(output_file, dpi=300)
plt.show()

print("\nEvaluation chart created successfully!")
print("Saved:", output_file)
