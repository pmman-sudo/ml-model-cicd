import sys

import mlflow
import mlflow.sklearn

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)

from src.config import load_config
from src.data import load_data_split


def check_thresholds(metrics, thresholds):
    """Return metrics that fail their configured minimum thresholds."""

    return [
        metric
        for metric, value in metrics.items()
        if value < thresholds[metric]
    ]


def evaluate_model(model_uri=None):
    """Evaluate a registered model using configured thresholds."""

    config = load_config()

    tracking_uri = config["mlflow"]["tracking_uri"]
    model_name = config["mlflow"]["registered_model_name"]
    staging_alias = config["mlflow"]["staging_alias"]

    test_size = config["dataset"]["test_size"]
    random_state = config["project"]["random_state"]
    thresholds = config["evaluation"]["thresholds"]

    mlflow.set_tracking_uri(tracking_uri)

    if model_uri is None:
        model_uri = f"models:/{model_name}@{staging_alias}"

    model = mlflow.sklearn.load_model(model_uri)

    _, X_test, _, y_test = load_data_split(
        test_size=test_size,
        random_state=random_state,
    )

    predictions = model.predict(X_test)

    metrics = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(
            y_test, predictions, zero_division=0
        ),
        "recall": recall_score(
            y_test, predictions, zero_division=0
        ),
        "f1_score": f1_score(
            y_test, predictions, zero_division=0
        ),
    }

    print("\nModel evaluation results:")

    for metric, value in metrics.items():
        threshold = thresholds[metric]
        status = "PASS" if value >= threshold else "FAIL"

        print(
            f"{metric}: {value:.4f} "
            f"(minimum: {threshold:.2f}) [{status}]"
        )

    failed_metrics = check_thresholds(metrics, thresholds)

    if failed_metrics:
        print("\nMODEL EVALUATION FAILED.")
        print("Metrics below threshold:", ", ".join(failed_metrics))
        return False

    print("\nMODEL EVALUATION PASSED.")
    print(f"Evaluated model: {model_name}")
    print(f"Model URI: {model_uri}")

    return True


if __name__ == "__main__":
    try:
        passed = evaluate_model()
        sys.exit(0 if passed else 1)
    except Exception as error:
        print(f"\nEvaluation error: {error}")
        sys.exit(1)
