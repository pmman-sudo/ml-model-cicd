import mlflow
import mlflow.sklearn

from mlflow.models import infer_signature
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)

from src.config import get_tracking_uri, load_config
from src.data import load_data_split


def train_model():
    """Train, evaluate and register a classification model."""

    config = load_config()

    tracking_uri = get_tracking_uri(config)
    experiment_name = config["mlflow"]["experiment_name"]
    model_name = config["mlflow"]["registered_model_name"]
    staging_alias = config["mlflow"]["staging_alias"]

    random_state = config["project"]["random_state"]
    test_size = config["dataset"]["test_size"]
    model_parameters = config["model"]["parameters"]

    if config["model"]["type"] != "RandomForestClassifier":
        raise ValueError(
            f"Unsupported model type: {config['model']['type']}"
        )

    mlflow.set_tracking_uri(tracking_uri)
    mlflow.set_experiment(experiment_name)

    X_train, X_test, y_train, y_test = load_data_split(
        test_size=test_size,
        random_state=random_state,
    )

    model = RandomForestClassifier(**model_parameters)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    metrics = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(y_test, predictions),
        "recall": recall_score(y_test, predictions),
        "f1_score": f1_score(y_test, predictions),
    }

    with mlflow.start_run(run_name="random-forest-training"):

        mlflow.log_params({
            "model_type": config["model"]["type"],
            **model_parameters,
            "test_size": test_size,
        })

        mlflow.log_metrics(metrics)

        signature = infer_signature(
            X_train,
            model.predict(X_train),
        )

        model_info = mlflow.sklearn.log_model(
            sk_model=model,
            name="random-forest-model",
            signature=signature,
            input_example=X_train.head(5),
            registered_model_name=model_name,
            serialization_format="cloudpickle",
        )

        client = mlflow.MlflowClient()

        client.set_registered_model_alias(
            name=model_name,
            alias=staging_alias,
            version=model_info.registered_model_version,
        )

    print("\nTraining completed successfully!")
    print("\nEvaluation metrics:")

    for metric, value in metrics.items():
        print(f"{metric}: {value:.4f}")

    print(f"\nRegistered model: {model_name}")
    print(f"Model version: {model_info.registered_model_version}")
    print(f"Model alias: {staging_alias}")

    return model, metrics


if __name__ == "__main__":
    train_model()
