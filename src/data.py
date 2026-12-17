
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "data" / "breast_cancer.csv"


def load_data_split(test_size=0.2, random_state=42):
    """Load the DVC-managed dataset and return a reproducible train/test split."""

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at {DATASET_PATH}. "
            "Run 'dvc pull' to retrieve the dataset."
        )

    dataset = pd.read_csv(DATASET_PATH)

    if "target" not in dataset.columns:
        raise ValueError("Dataset must contain a 'target' column.")

    X = dataset.drop(columns=["target"])
    y = dataset["target"]

    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
