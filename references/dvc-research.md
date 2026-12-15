# DVC Research

**Research date:** 15 December 2026
**Official website:** https://dvc.org/
**Documentation:** https://dvc.org/doc

## 1. Overview

DVC (Data Version Control) is an open-source tool designed to manage data, machine learning models, experiments, and reproducible machine learning pipelines.

It extends Git-based workflows by helping teams track large datasets and model files without storing the actual large files directly in Git repositories.

DVC works alongside Git and supports collaboration through shared remote storage.

## 2. Core Capabilities

### Data and Model Versioning

DVC tracks datasets and model artifacts using metadata files stored in Git.

The actual large files can be stored in remote storage locations, while Git tracks the corresponding DVC metadata.

This allows teams to:

- Track changes to datasets and model artifacts.
- Associate data versions with Git commits.
- Reproduce earlier versions of datasets.
- Share large files through configured remote storage.
- Maintain a history of machine learning assets.

### Pipeline Management

DVC pipelines define machine learning workflows as stages with dependencies and outputs.

A pipeline can represent activities such as:

1. Data preparation.
2. Feature engineering.
3. Model training.
4. Model evaluation.

DVC uses dependency information to determine which stages need to be executed again when inputs or pipeline definitions change.

This supports reproducibility and avoids unnecessarily rerunning unchanged stages.

### Experiment Management

DVC supports experiment tracking and comparison through its experiment management features.

Teams can:

- Run experiments with different parameters.
- Track experiment results.
- Compare metrics across experiments.
- Associate experiments with project code and data.
- Reproduce selected experiments.

### Remote Storage

DVC supports remote storage for datasets and other tracked artifacts.

Depending on configuration, remote storage can use services such as Amazon S3, Azure Blob Storage, Google Cloud Storage, and other supported backends.

## 3. Advantages

- Extends Git workflows to large datasets and model artifacts.
- Supports data and model versioning.
- Helps reproduce machine learning pipelines.
- Tracks dependencies between pipeline stages.
- Supports experiment comparison.
- Integrates with CI/CD workflows.
- Allows teams to use their preferred remote storage.
- Complements experiment tracking platforms such as MLflow.

## 4. Limitations and Considerations

- Requires additional configuration for remote storage and collaboration.
- Teams must manage storage credentials and permissions.
- Users need to understand DVC metadata, stages, dependencies, and remote configuration.
- DVC does not replace a complete model-serving platform.
- It is not a direct replacement for MLflow's centralized model registry and experiment tracking interface.
- Reproducibility still depends on managing code, dependencies, data, and execution environments correctly.

## 5. Relevance to This Project

DVC is not currently implemented in this project.

The existing pipeline uses the Breast Cancer Wisconsin dataset provided through Scikit-learn and records training parameters, metrics, and registered model versions using MLflow.

DVC could extend this implementation by:

1. Tracking a locally maintained or externally sourced dataset.
2. Versioning processed datasets and generated model artifacts.
3. Defining reproducible stages for data preparation, training, and evaluation.
4. Tracking dependencies between pipeline stages.
5. Supporting reproducible experiments across Git commits.
6. Storing larger datasets and artifacts in remote storage.

For example, a future DVC pipeline could define data preparation, model training, and model evaluation as separate stages.

MLflow could continue to manage experiment metadata and registered model versions, while DVC manages dataset versions and pipeline dependencies.

## 6. Recommended Improvements

If dataset and pipeline reproducibility become more important as the project grows:

- Introduce DVC to track datasets and generated artifacts.
- Configure a remote storage backend such as Amazon S3.
- Define pipeline stages for data preparation, training, and evaluation.
- Track changes to pipeline definitions through Git.
- Integrate DVC commands into GitHub Actions.
- Record the relationship between dataset versions, Git commits, and MLflow experiment runs.

These improvements would make it easier to reproduce model results using the same code and data versions.

## 7. Assessment

DVC is a useful complementary tool for this project rather than a direct replacement for MLflow.

Its strongest contribution would be dataset versioning, artifact management, and reproducible pipeline execution.

MLflow should remain responsible for experiment tracking and model registration in the current implementation. DVC could be introduced when the project requires more comprehensive dataset and pipeline version control.

## 8. Official References

1. DVC Documentation: https://dvc.org/doc
2. DVC User Guide: https://dvc.org/doc/user-guide
3. DVC Data and Model Versioning: https://dvc.org/doc/use-cases/versioning-data-and-model-files
4. DVC Pipelines: https://dvc.org/doc/user-guide/pipelines
5. DVC Experiments: https://dvc.org/doc/user-guide/experiment-management
