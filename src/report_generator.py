
import pandas as pd
from pathlib import Path


def generate_report(data, output_file="outputs/manganese_analysis_report.csv"):
    """Save analysis results as a CSV report."""

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    report = pd.DataFrame(data)
    report.to_csv(output_path, index=False)

    print("Report generated successfully!")
    print("Saved at:", output_path)

    return output_path
