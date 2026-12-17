# ML Model CI/CD Pipeline

An MLOps project demonstrating reproducible machine learning training, experiment tracking, dataset versioning, model registration, automated evaluation, and controlled model promotion using Python, Scikit-learn, MLflow, DVC, and GitHub Actions.

## Project Overview

This project implements a machine learning CI/CD workflow using the Breast Cancer Wisconsin dataset and a Random Forest classifier.

The pipeline prepares and versions the dataset with DVC, trains a model, records experiment parameters and evaluation metrics in MLflow, registers model versions, evaluates models against configurable quality thresholds, and promotes approved model versions from staging to production.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application and pipeline development |
| Scikit-learn | Dataset preparation and model training |
| MLflow | Experiment tracking and model registry |
| DVC | Dataset versioning and reproducibility |
| Pandas | Dataset handling |
| PyYAML | Configuration management |
| Pytest | Automated testing |
| GitHub Actions | CI and release workflow automation |

## Project Structure

```text
ml-model-cicd/
|-- .dvc/
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|       |-- model-release.yml
|-- configs/
|   |-- config.yaml
|-- data/
|   |-- breast_cancer.csv.dvc
|-- diagrams/
|-- references/
|   |-- dvc-research.md
|   |-- mlflow-research.md
|   |-- wandb-research.md
|-- report/
|   |-- comparison-report.md
|-- src/
|   |-- config.py
|   |-- data.py
|   |-- evaluate.py
|   |-- prepare_data.py
|   |-- promote.py
|   |-- train.py
|-- tests/
|   |-- test_model.py
|   |-- test_promote.py
|   |-- test_training.py
|-- .dvcignore
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Pipeline Workflow

1. Load project settings from `configs/config.yaml`.
2. Prepare or retrieve the Breast Cancer Wisconsin dataset.
3. Track the dataset version using DVC.
4. Load and split the dataset reproducibly.
5. Train a Random Forest classifier.
6. Log model parameters, metrics, and artifacts to MLflow.
7. Register the trained model and assign it the staging alias.
8. Evaluate the registered model against configured quality thresholds.
9. Promote the exact evaluated staging version to production only when all thresholds pass.

## Dataset Versioning with DVC

The dataset is stored locally as `data/breast_cancer.csv` and tracked through the Git-managed pointer file `data/breast_cancer.csv.dvc`.

To retrieve a dataset from a configured DVC remote:

```bash
dvc pull
```

To check dataset consistency:

```bash
dvc status
```

**Current limitation:** The DVC pointer is tracked in Git, but no DVC remote storage is configured yet. Consequently, `dvc pull` from a fresh clone is not currently available.

The `src.prepare_data` module can regenerate the dataset from Scikit-learn when the CSV is missing. The regenerated file has been verified byte-for-byte against the original tracked dataset.

Both GitHub Actions workflows run this preparation step before tests and model execution. This is a bootstrap mechanism, not a replacement for a configured DVC remote.

## Evaluation Results

Latest recorded local evaluation:

| Metric | Result | Minimum Threshold |
|---|---:|---:|
| Accuracy | 0.9561 | 0.95 |
| Precision | 0.9589 | 0.95 |
| Recall | 0.9722 | 0.95 |
| F1-score | 0.9655 | 0.95 |

These thresholds are illustrative project settings. They are not clinically validated acceptance criteria.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/pmman-sudo/ml-model-cicd.git
cd ml-model-cicd
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Prepare the dataset

```powershell
python -m src.prepare_data
```

### 5. Run automated tests

```powershell
python -m pytest -v
```

### 6. Train and register a model

```powershell
python -m src.train
```

### 7. Evaluate the staging model

```powershell
python -m src.evaluate
```

### 8. Promote an approved model

```powershell
python -m src.promote
```

## Persistent MLflow Backend

The default local configuration uses:

```yaml
mlflow:
  tracking_uri: sqlite:///mlflow.db
```

This is suitable for local development, but it does not provide shared or durable registry state across ephemeral GitHub Actions runners.

For a persistent deployment, configure:

- A shared MLflow Tracking Server.
- PostgreSQL as the backend store for experiment and model registry metadata.
- Durable object storage, such as Amazon S3, for model artifacts.
- Network access and credentials for CI and release jobs.

Example server configuration:

```bash
mlflow server \
  --host 0.0.0.0 \
  --port 5000 \
  --backend-store-uri "$MLFLOW_BACKEND_STORE_URI" \
  --default-artifact-root "$MLFLOW_ARTIFACT_ROOT"
```

Configure the client to use the shared tracking server:

```powershell
$env:MLFLOW_TRACKING_URI = "https://your-mlflow-server.example.com"
```

The application supports this override through `get_tracking_uri()` in `src/config.py`. The environment override is covered by automated tests.

**Deployment status:** The shared PostgreSQL backend and durable artifact store are documented as the production architecture, but have not yet been provisioned or tested in this project. The current local SQLite setup remains the default.

## Automated Workflows

### Continuous Integration

`.github/workflows/ci.yml` runs on pushes and pull requests targeting `main`.

It:

1. Checks out the repository.
2. Installs Python dependencies.
3. Prepares the dataset if it is missing.
4. Runs automated tests.
5. Trains and registers a model.
6. Evaluates the registered staging model.

### Model Release

`.github/workflows/model-release.yml` is manually triggered using GitHub Actions.

It prepares the dataset, runs automated tests, trains a staging model, evaluates it, and promotes it only when evaluation succeeds.

The GitHub `production` environment can be configured with required reviewers and deployment protection rules.

**Important:** Until a shared MLflow backend is configured, model registry state and artifacts created on GitHub-hosted runners are ephemeral.

## Model Promotion Gate

Production promotion is conditional on the evaluation of the exact staging model version.

The automated tests verify both outcomes:

- Successful evaluation allows the evaluated staging version to receive the production alias.
- Failed evaluation blocks promotion and leaves the production alias unchanged.

The test suite explicitly checks for the message:

```text
PROMOTION BLOCKED: Model evaluation failed.
```

## Testing

The project currently contains eleven automated tests covering:

- Dataset shape and reproducibility.
- Random Forest training and predictions.
- Metric threshold evaluation.
- Configuration loading.
- Default MLflow tracking URI.
- Environment-based MLflow tracking URI override.
- Blocking promotion when evaluation fails.
- Promoting the exact staging version when evaluation succeeds.

Latest local verification:

```text
11 passed
```

## Implementation Scope and Limitations

- The core training, evaluation, and promotion pipeline has been implemented and tested locally.
- DVC tracks the dataset through a Git-managed pointer file.
- No DVC remote has been configured; fresh environments currently regenerate the dataset from Scikit-learn.
- MLflow currently uses a local SQLite tracking database and local artifact storage by default.
- The application supports an environment-based tracking URI override.
- A shared MLflow server, persistent PostgreSQL backend, and durable artifact store remain deployment work.
- GitHub Actions workflows include dataset preparation, automated testing, training, and evaluation or promotion.
- Model serving, live monitoring, and clinical validation are outside the current implementation scope.
- W&B and the alternative MLOps tools are covered in the research documentation; they are not implemented as runtime integrations.

## Project Status

Core local ML pipeline implemented and verified. Dataset versioned with DVC locally. Dataset regeneration verified against the DVC-tracked content. Both GitHub Actions workflows updated with dataset preparation. Eleven automated tests passing, including promotion-blocking and successful-promotion tests.

Persistent MLflow infrastructure and DVC remote storage remain documented deployment tasks.

## Research References

- [MLflow Documentation](https://mlflow.org/docs/latest/)
- [DVC Documentation](https://dvc.org/doc)
- [Weights & Biases Documentation](https://docs.wandb.ai/)
