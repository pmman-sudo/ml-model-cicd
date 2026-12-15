# ML Model CI/CD Pipeline

An MLOps project demonstrating reproducible machine learning training, experiment tracking, model registration, automated evaluation, and controlled model promotion using Python, Scikit-learn, MLflow, and GitHub Actions.

## Project Overview

This project implements a machine learning CI/CD workflow using the Breast Cancer Wisconsin dataset and a Random Forest classifier.

The pipeline automates model training, records experiment parameters and evaluation metrics, registers model versions, evaluates models against configurable quality thresholds, and promotes approved model versions from staging to production.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application and pipeline development |
| Scikit-learn | Dataset preparation and model training |
| MLflow | Experiment tracking and model registry |
| Pandas | Dataset handling |
| PyYAML | Configuration management |
| Pytest | Automated testing |
| GitHub Actions | CI and release workflow automation |

## Project Structure

```text
ml-model-cicd/
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|       |-- model-release.yml
|-- configs/
|   |-- config.yaml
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
|   |-- promote.py
|   |-- train.py
|-- tests/
|   |-- test_model.py
|   |-- test_promote.py
|   |-- test_training.py
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Pipeline Workflow

1. Load project settings from `configs/config.yaml`.
2. Load and split the Breast Cancer Wisconsin dataset reproducibly.
3. Train a Random Forest classifier.
4. Log model parameters, metrics, and artifacts to MLflow.
5. Register the trained model and assign it the staging alias.
6. Evaluate the registered model against configured thresholds.
7. Promote the exact evaluated staging version to production only when all thresholds pass.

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
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run automated tests

```powershell
python -m pytest -v
```

### 5. Train and register a model

```powershell
python -m src.train
```

### 6. Evaluate the staging model

```powershell
python -m src.evaluate
```

### 7. Promote an approved model

```powershell
python -m src.promote
```

## Automated Workflows

### Continuous Integration

`.github/workflows/ci.yml` runs on pushes and pull requests targeting `main`.

It installs dependencies, runs automated tests, trains and registers a model, and evaluates the registered staging model.

### Model Release

`.github/workflows/model-release.yml` is manually triggered using GitHub Actions.

It runs tests, trains a staging model, evaluates it, and promotes it only when evaluation succeeds.

The GitHub `production` environment can be configured with required reviewers and deployment protection rules.

## Testing

The project currently contains nine automated tests covering:

- Dataset shape and reproducibility.
- Random Forest training and predictions.
- Metric threshold evaluation.
- Configuration loading.
- Blocking promotion when evaluation fails.
- Promoting the exact staging version when evaluation succeeds.

## Implementation Scope and Limitations

- The pipeline has been implemented and tested locally.
- MLflow currently uses a local SQLite tracking database and local artifact storage.
- Both GitHub Actions workflows have been successfully executed on GitHub. The CI workflow passed on push, and the manually triggered release workflow also completed successfully.
- The release workflow currently uses an ephemeral GitHub runner. Its local MLflow registry and artifacts do not provide durable production state after the runner is removed.
- A shared MLflow tracking server, persistent database, and durable artifact store are required for a production deployment.
- Model serving, live monitoring, and clinical validation are outside the current implementation scope.

## Project Status

Core local pipeline implementation completed. Automated tests passing (9/9). Research documentation and architecture diagram completed. GitHub Actions CI and manual release workflows successfully executed.

## Research References

- [MLflow Documentation](https://mlflow.org/docs/latest/)
- [DVC Documentation](https://dvc.org/doc)
- [Weights & Biases Documentation](https://docs.wandb.ai/)
