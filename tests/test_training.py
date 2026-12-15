import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from src.data import load_data_split


def test_dataset_split_has_expected_shapes():
    X_train, X_test, y_train, y_test = load_data_split()

    assert len(X_train) > 0
    assert len(X_test) > 0
    assert len(X_train) + len(X_test) == 569
    assert X_train.shape[1] == 30
    assert len(y_train) == len(X_train)
    assert len(y_test) == len(X_test)


def test_dataset_split_is_reproducible():
    first_split = load_data_split()
    second_split = load_data_split()

    for first, second in zip(first_split, second_split):
        if isinstance(first, pd.DataFrame):
            pd.testing.assert_frame_equal(first, second)
        else:
            pd.testing.assert_series_equal(first, second)

def test_random_forest_can_train_and_predict():
    X_train, X_test, y_train, y_test = load_data_split()

    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=5,
        random_state=42,
    )

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    assert len(predictions) == len(y_test)
    assert set(predictions).issubset({0, 1})

    accuracy = accuracy_score(y_test, predictions)
    assert accuracy >= 0.95