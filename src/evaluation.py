
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)


def evaluate_model(y_true, y_pred):
    """Evaluate classification model predictions."""

    print("\nMODEL EVALUATION")
    print("-------------------------")

    print("Accuracy:", accuracy_score(y_true, y_pred))

    print(
        "Precision:",
        precision_score(
            y_true, y_pred,
            average="weighted",
            zero_division=0
        )
    )

    print(
        "Recall:",
        recall_score(
            y_true, y_pred,
            average="weighted",
            zero_division=0
        )
    )

    print(
        "F1 Score:",
        f1_score(
            y_true, y_pred,
            average="weighted",
            zero_division=0
        )
    )

    print("\nDetailed Report:")
    print(classification_report(
        y_true, y_pred,
        zero_division=0
    ))
