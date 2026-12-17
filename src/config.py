
import os
from pathlib import Path

import yaml


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "configs" / "config.yaml"


def load_config():
    """Load project settings from the YAML configuration file."""

    with CONFIG_PATH.open("r", encoding="utf-8") as config_file:
        config = yaml.safe_load(config_file)

    if not isinstance(config, dict):
        raise ValueError("Configuration file must contain a YAML mapping.")

    return config


def get_tracking_uri(config):
    """Return the configured MLflow URI, allowing an environment override."""

    return (
        os.getenv("MLFLOW_TRACKING_URI")
        or config["mlflow"]["tracking_uri"]
    )
