# MLOps Platform Comparison Report

**Research date:** 15 December 2026
**Project:** ML Model CI/CD Pipeline
**Platforms evaluated:** MLflow, DVC, and Weights & Biases

## 1. Executive Summary

This report evaluates three tools used in machine learning lifecycle management: MLflow, DVC (Data Version Control), and Weights & Biases (W&B).

The comparison focuses on experiment tracking, data and model versioning, pipeline reproducibility, collaboration, integration, and suitability for the current ML Model CI/CD project.

The project currently uses MLflow for experiment tracking, model registration, evaluation, and controlled model promotion. DVC and W&B were researched as alternative or complementary tools but have not been implemented.

Based on the project's current requirements, MLflow is the recommended platform to retain. DVC could complement it by providing dataset versioning and reproducible pipeline management. W&B is a strong alternative where advanced experiment visualization, hyperparameter optimization, and team collaboration are priorities.

## 2. Project Context

The project implements a machine learning CI/CD workflow using:

- Python 3.12.
- Scikit-learn.
- The Breast Cancer Wisconsin dataset.
- A Random Forest classifier.
- MLflow for experiment tracking and model registration.
- Pytest for automated testing.
- GitHub Actions for CI and release workflow automation.

The pipeline trains a model, logs parameters and metrics, registers model versions, evaluates models against configured thresholds, and promotes an approved staging version to production.

The evaluation metrics recorded in the latest local run were:

| Metric | Result | Configured Threshold |
|---|---:|---:|
| Accuracy | 0.9561 | 0.95 |
| Precision | 0.9589 | 0.95 |
| Recall | 0.9722 | 0.95 |
| F1-score | 0.9655 | 0.95 |

These thresholds are illustrative project settings and are not clinically validated acceptance criteria.

## 3. Platform Overview

### 3.1 MLflow

MLflow is an open-source machine learning lifecycle platform.

Its main capabilities include experiment tracking, model logging, model evaluation, and model registry functionality.

Key features:
- Records experiment parameters and evaluation metrics.
- Stores model artifacts.
- Provides experiment comparison through its tracking interface.
- Supports model versioning and lineage.
- Provides model aliases for lifecycle management.
- Supports local and remote tracking architectures.

MLflow is particularly relevant to projects requiring model tracking and registry capabilities within automated training and release workflows.

### 3.2 DVC

DVC is an open-source tool that extends Git workflows to datasets, machine learning artifacts, experiments, and reproducible pipelines.

Key features:
- Tracks datasets and model files through Git-managed metadata.
- Supports remote storage for large files.
- Defines pipeline stages and dependencies.
- Helps reproduce machine learning workflows.
- Supports experiment management and comparison.
- Integrates with CI/CD processes.

DVC is particularly useful when dataset versioning and reproducibility are important requirements.

### 3.3 Weights & Biases

Weights & Biases is a machine learning development platform focused on experiment tracking, visualization, artifact management, and collaboration.

Key features:
- Records training parameters and evaluation metrics.
- Provides interactive experiment dashboards.
- Supports hyperparameter optimization through Sweeps.
- Tracks datasets and model artifacts.
- Provides model registry functionality.
- Supports reports and collaborative analysis.

W&B is particularly useful for teams that need detailed experiment visualization and collaborative model development.

## 4. Comparative Analysis

| Evaluation Area | MLflow | DVC | Weights & Biases |
|---|---|---|---|
| Experiment tracking | Core capability | Experiment management | Core capability |
| Hyperparameter optimization | Can integrate with search tools | Supports experiment workflows | Built-in Sweeps |
| Dataset versioning | Artifact tracking | Strong Git-based data versioning | Artifact tracking |
| Model versioning | Model Registry | File and artifact versioning | Model Registry |
| Pipeline reproducibility | Supports lifecycle workflows | Strong dependency-based pipelines | Supports experiment workflows |
| Experiment visualization | Tracking UI | More Git/workflow-oriented | Rich interactive dashboards |
| Artifact management | Model and run artifacts | DVC-tracked files and remote storage | Versioned Artifacts |
| Collaboration | Shared tracking server and registry | Git and remote storage workflows | Collaboration and reporting features |
| CI/CD integration | APIs and automation | Pipeline and Git integration | API and workflow integration |
| Deployment flexibility | Local and self-hosted or managed configurations | Git-based and remote-storage workflows | Depends on selected service and deployment arrangement |

The platforms overlap in some areas, but they are not identical products. DVC focuses strongly on data and pipeline versioning, while MLflow and W&B provide broader experiment tracking and model management capabilities.

## 5. Advantages and Limitations

### MLflow

**Advantages**
- Combines experiment tracking and model registry functionality.
- Supports model versioning, lineage, and aliases.
- Integrates with Scikit-learn and other machine learning frameworks.
- Supports local development and remote tracking infrastructure.
- Provides APIs suitable for automated workflows.

**Limitations**
- Shared tracking requires infrastructure configuration.
- Persistent metadata and artifact storage must be configured.
- Teams must manage access controls and tracking infrastructure.

### DVC

**Advantages**
- Strong dataset and model file versioning.
- Supports reproducible pipeline stages.
- Integrates with Git-based development.
- Supports remote storage.
- Complements experiment tracking tools.

**Limitations**
- Requires additional configuration for remote storage.
- Pipeline and metadata concepts introduce a learning curve.
- Does not replace a centralized experiment tracking and model registry platform.

### Weights & Biases

**Advantages**
- Interactive experiment dashboards.
- Built-in hyperparameter Sweeps.
- Artifact versioning and lineage.
- Model registry and reporting capabilities.
- Strong collaboration features.

**Limitations**
- Requires account and workflow integration.
- Hosted capabilities depend on the selected service arrangement.
- Usage plans, access controls, and data governance need evaluation.
- May introduce unnecessary overhead for smaller projects.

## 6. Project-Specific Evaluation

### Why MLflow Fits the Current Implementation

MLflow is already integrated into the training and release workflow.

The implementation uses it to:

1. Record Random Forest training parameters.
2. Log accuracy, precision, recall, and F1-score.
3. Store the trained model artifact.
4. Register model versions.
5. Assign the staging alias.
6. Evaluate a specific registered model version.
7. Promote the exact evaluated version to production when all thresholds pass.

Replacing MLflow at this stage would require unnecessary changes to working pipeline functionality.

### Where DVC Could Add Value

DVC could improve the project by tracking dataset versions and defining reproducible stages for data preparation, training, and evaluation.

It would be especially valuable if the project later uses externally sourced datasets, larger files, or multiple dataset versions.

DVC could work alongside MLflow rather than replace it.

### Where W&B Could Add Value

W&B could provide richer experiment dashboards and automated hyperparameter searches.

It may become useful if the project expands to multiple model architectures, larger experiment volumes, or collaborative model development.

However, these capabilities are not essential to the current implementation.

## 7. Recommendation

**Recommended platform: MLflow**

Retain MLflow as the primary experiment tracking and model registry platform.

The reasons are:

- It is already integrated into the project.
- Its tracking and registry capabilities meet the current requirements.
- Model versioning and aliases support the implemented promotion process.
- Its Python and Scikit-learn integrations fit the existing architecture.
- Retaining it avoids unnecessary migration work.

**Recommended complementary tool: DVC**

Consider introducing DVC when dataset versioning and pipeline reproducibility become more important.

**Alternative platform: Weights & Biases**

Consider W&B if advanced experiment visualization, hyperparameter Sweeps, and collaborative analytics become major priorities.

The recommendation is based on the requirements and scope of this project, not on a claim that one platform is universally superior.

## 8. Implementation Status and Limitations

The current project has implemented MLflow locally.

DVC and W&B have been researched but have not been integrated into the application.

Additional implementation considerations:

- MLflow currently uses a local SQLite tracking database and local artifact storage.
- GitHub Actions workflow files have been created and syntax-checked, but successful GitHub-hosted execution remains to be verified.
- The release workflow uses an ephemeral GitHub runner, so its local MLflow registry and artifacts do not provide durable production state after the runner is removed.
- A shared MLflow tracking server, persistent database, and durable artifact store are required for a production-oriented release workflow.
- Model serving, live monitoring, and clinical validation are outside the current implementation scope.
- The configured model evaluation thresholds are illustrative and have not been clinically validated.

## 9. Conclusion

MLflow is the most suitable choice for the current ML Model CI/CD project because it already provides the experiment tracking, model registration, versioning, and alias-based promotion functionality required by the implementation.

DVC offers complementary capabilities for dataset versioning and reproducible pipelines, while Weights & Biases provides strong experiment visualization and collaborative analytics.

The recommended approach is to retain MLflow, consider DVC as a future addition, and evaluate W&B if collaboration and advanced experiment analysis become more important.

## 10. Official References

### MLflow
- https://mlflow.org/docs/latest/
- https://mlflow.org/docs/latest/tracking/
- https://mlflow.org/docs/latest/ml/model-registry/

### DVC
- https://dvc.org/doc
- https://dvc.org/doc/user-guide
- https://dvc.org/doc/use-cases/versioning-data-and-model-files

### Weights & Biases
- https://docs.wandb.ai/
- https://docs.wandb.ai/guides/track
- https://docs.wandb.ai/guides/sweeps
- https://docs.wandb.ai/guides/artifacts
- https://docs.wandb.ai/guides/model_registry
