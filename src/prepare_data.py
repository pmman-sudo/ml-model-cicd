from pathlib import Path

from sklearn.datasets import load_breast_cancer


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "data" / "breast_cancer.csv"


def prepare_data():
    """Create the dataset CSV when it is not already available."""

    if DATASET_PATH.exists():
        print(f"Dataset already exists: {DATASET_PATH}")
        return

    DATASET_PATH.parent.mkdir(parents=True, exist_ok=True)

    dataset = load_breast_cancer(as_frame=True)
    dataset.frame.to_csv(DATASET_PATH, index=False)

    print(f"Dataset generated: {DATASET_PATH}")
    print(f"Rows: {len(dataset.frame)}")
    print(f"Columns: {len(dataset.frame.columns)}")


if __name__ == "__main__":
    prepare_data()
