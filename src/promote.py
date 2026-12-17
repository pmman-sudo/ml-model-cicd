import mlflow

from src.config import get_tracking_uri, load_config
from src.evaluate import evaluate_model


def promote_model():
    """Promote the exact evaluated staging version to production."""

    config = load_config()

    tracking_uri = get_tracking_uri(config)
    model_name = config["mlflow"]["registered_model_name"]
    staging_alias = config["mlflow"]["staging_alias"]
    production_alias = config["mlflow"]["production_alias"]

    mlflow.set_tracking_uri(tracking_uri)

    client = mlflow.MlflowClient()

    print("\nStarting production promotion...")

    try:
        staging_version = client.get_model_version_by_alias(
            name=model_name,
            alias=staging_alias,
        )

        version = staging_version.version
        model_uri = f"models:/{model_name}/{version}"

        print(f"\nStaging model version: {version}")
        print("\nEvaluating the exact staging version...")

        evaluation_passed = evaluate_model(model_uri=model_uri)

        if not evaluation_passed:
            print("\nPROMOTION BLOCKED: Model evaluation failed.")
            return False

        client.set_registered_model_alias(
            name=model_name,
            alias=production_alias,
            version=version,
        )

        print("\nMODEL PROMOTED SUCCESSFULLY.")
        print(f"Model: {model_name}")
        print(f"Production version: {version}")
        print(f"Production alias: {production_alias}")

        return True

    except Exception as error:
        print(f"\nPROMOTION FAILED: {error}")
        return False


if __name__ == "__main__":
    success = promote_model()

    if not success:
        raise SystemExit(1)
