# MLflow Research

**Research date:** 15 December 2026
**Official website:** https://mlflow.org/
**Documentation:** https://mlflow.org/docs/latest/

## 1. Overview

MLflow is an open-source platform for managing the machine learning lifecycle. It provides experiment tracking, model logging, model evaluation, and model registry capabilities.

It helps teams record training experiments, compare model results, manage model versions, and organize the movement of models through development and production workflows.

## 2. Core Capabilities

### Experiment Tracking

MLflow Tracking records information about machine learning experiments, including:

- Parameters used during model training.
- Evaluation metrics such as accuracy, precision, recall, and F1-score.
- Run metadata and tags.
- Model files and other experiment artifacts.

The MLflow Tracking UI allows users to inspect and compare experiment runs, search by parameters or metrics, and view recorded results.

### Model Registry

The MLflow Model Registry provides a centralized system for managing registered models.

Its capabilities include:

- Model versioning.
- Model lineage, connecting models to their originating experiments and runs.
- Model aliases for referencing versions.
- Metadata tags and model descriptions.
- API and UI access to registered models.

Aliases can provide meaningful references such as `staging` and `production`, allowing applications and workflows to identify model versions without hardcoding version numbers.

### Storage Architecture

MLflow uses two main storage components:

**Backend store:** Stores experiment and run metadata, including parameters, metrics, timestamps, and model-related metadata.

**Artifact store:** Stores larger files, including model weights, images, datasets, and other generated artifacts.

Supported storage options include local storage and databases for backend metadata, as well as object storage services such as Amazon S3 and Azure Blob Storage for artifacts.

An MLflow Tracking Server can provide a shared interface for clients and remote storage.

## 3. Advantages

- Provides experiment tracking and model version management in one platform.
- Supports model lineage and reproducibility through recorded run information.
- Offers a user interface for comparing experiments.
- Supports local development and remote tracking architectures.
- Integrates with popular machine learning libraries, including Scikit-learn.
- Provides APIs that can be incorporated into automated CI/CD workflows.
- Supports model aliases for controlled model lifecycle management.

## 4. Limitations and Considerations

- A shared tracking server and persistent storage require additional infrastructure and configuration.
- Local tracking and artifact storage are convenient for development but are not automatically durable across ephemeral CI runners.
- Remote artifact storage requires appropriate credentials, access controls, and configuration.
- Teams must manage the security and availability of their tracking infrastructure.
- Model registry and tracking data require suitable database and artifact storage configuration for reliable shared use.

## 5. Relevance to This Project

MLflow is the primary experiment tracking and model registry platform in this project.

The implementation uses MLflow to:

1. Record Random Forest training parameters.
2. Log accuracy, precision, recall, and F1-score.
3. Store the trained Scikit-learn model.
4. Register model versions.
5. Assign the `staging` alias to a newly registered model.
6. Load and evaluate a specific registered model version.
7. Promote the exact evaluated version to the `production` alias when all configured thresholds pass.

The project currently uses:

- A local SQLite tracking database: `sqlite:///mlflow.db`.
- Local artifact storage.
- The MLflow Scikit-learn integration.
- Model Registry aliases for staging and production.

This setup demonstrates the core model lifecycle locally. It does not yet provide a shared, persistent MLflow service for GitHub-hosted production releases.

## 6. Recommended Improvements

For a more production-oriented implementation:

- Deploy a shared MLflow Tracking Server.
- Use a persistent database such as PostgreSQL for shared tracking and registry metadata.
- Configure durable artifact storage, such as Amazon S3.
- Secure the tracking server and manage storage credentials through secrets or an appropriate identity mechanism.
- Configure GitHub Actions to use the shared tracking server rather than a runner-local SQLite database.
- Add access controls, backups, and operational monitoring.

These improvements would allow model metadata and artifacts to remain available across CI/CD runs and different environments.

## 7. Assessment

MLflow is a strong fit for this project's requirements because it provides experiment tracking, model registration, versioning, and alias-based promotion in a single platform.

Its integration with Scikit-learn and Python makes it practical for the implemented Random Forest pipeline. The current local implementation demonstrates these capabilities, while a shared tracking server and durable artifact storage remain important steps before production use.

## 8. Official References

1. MLflow Tracking: https://mlflow.org/docs/latest/tracking/
2. MLflow Backend Stores: https://mlflow.org/docs/latest/tracking/backend-stores/
3. MLflow Artifact Stores: https://mlflow.org/docs/latest/ml/tracking/artifact-stores/
4. MLflow Tracking Server: https://mlflow.org/docs/latest/tracking/server/
5. MLflow Model Registry: https://mlflow.org/docs/latest/ml/model-registry/
