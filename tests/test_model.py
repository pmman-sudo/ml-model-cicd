from src.config import get_tracking_uri, load_config
from src.evaluate import check_thresholds


def test_all_metrics_pass_thresholds():
    metrics = {
        "accuracy": 0.96,
        "precision": 0.97,
        "recall": 0.98,
        "f1_score": 0.96,
    }

    thresholds = {
        "accuracy": 0.95,
        "precision": 0.95,
        "recall": 0.95,
        "f1_score": 0.95,
    }

    assert check_thresholds(metrics, thresholds) == []


def test_metric_at_threshold_passes():
    metrics = {
        "accuracy": 0.95,
        "precision": 0.95,
        "recall": 0.95,
        "f1_score": 0.95,
    }

    thresholds = {
        "accuracy": 0.95,
        "precision": 0.95,
        "recall": 0.95,
        "f1_score": 0.95,
    }

    assert check_thresholds(metrics, thresholds) == []


def test_metrics_below_threshold_are_identified():
    metrics = {
        "accuracy": 0.94,
        "precision": 0.97,
        "recall": 0.93,
        "f1_score": 0.96,
    }

    thresholds = {
        "accuracy": 0.95,
        "precision": 0.95,
        "recall": 0.95,
        "f1_score": 0.95,
    }

    failed = check_thresholds(metrics, thresholds)

    assert set(failed) == {"accuracy", "recall"}


def test_configuration_loads_expected_settings():
    config = load_config()

    assert config["model"]["name"] == "breast-cancer-classifier"
    assert config["mlflow"]["staging_alias"] == "staging"
    assert config["mlflow"]["production_alias"] == "production"
    assert config["evaluation"]["thresholds"]["accuracy"] == 0.95


def test_tracking_uri_uses_yaml_default_when_environment_is_unset(monkeypatch):
    monkeypatch.delenv("MLFLOW_TRACKING_URI", raising=False)

    config = load_config()

    assert get_tracking_uri(config) == config["mlflow"]["tracking_uri"]


def test_tracking_uri_uses_environment_override(monkeypatch):
    expected_uri = "https://mlflow.example.com"

    monkeypatch.setenv("MLFLOW_TRACKING_URI", expected_uri)

    config = load_config()

    assert get_tracking_uri(config) == expected_uri
