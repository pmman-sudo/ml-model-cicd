from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split


def load_data_split(test_size=0.2, random_state=42):
    """Load the dataset and return a reproducible train/test split."""

    dataset = load_breast_cancer(as_frame=True)

    X = dataset.data
    y = dataset.target

    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )