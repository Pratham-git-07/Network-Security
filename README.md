# Network Security — Phishing Website Detection

An end-to-end Machine Learning and MLOps project focused on detecting phishing websites using supervised binary classification. The project implements a modular ML pipeline covering data ingestion, validation, transformation, model training, experiment tracking, and batch prediction through a FastAPI application.

## Project Overview

Phishing attacks remain a significant cybersecurity threat. This project aims to classify website records as either legitimate or phishing based on engineered website and URL-related features.

The system uses a trained machine learning pipeline to process input features and generate predictions. It also incorporates MLOps practices to make the workflow modular, reproducible, and easier to maintain.

**Current application functionality:** Upload a CSV containing the required engineered features and download a CSV containing the model's predictions.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Database | MongoDB Atlas |
| Experiment Tracking | MLflow |
| API Development | FastAPI |
| Data Validation | PyYAML, SciPy |
| Model Serialization | Joblib / Pickle |
| Development Environment | VS Code |

## Project Architecture

The project follows a modular, component-based architecture.

```text
Network-Security/
│
├── Artifacts/
│   └── trained/
│       └── model.pkl
│
├── data_schema/
│   └── schema.yaml
│
├── network_data/
│   └── EDA.ipynb
│
├── nsecurity/
│   ├── components/
│   │   ├── ingestion.py
│   │   ├── validation.py
│   │   ├── transformation.py
│   │   └── model_trainer.py
│   │
│   ├── configurations/
│   │   ├── ingestion_config.py
│   │   ├── validation_config.py
│   │   ├── transformation_config.py
│   │   └── trainer_config.py
│   │
│   ├── database/
│   │   └── etl_pipeline.py
│   │
│   ├── entity/
│   │   └── artifact_entity.py
│   │
│   ├── exceptions/
│   │   └── exception.py
│   │
│   ├── logging/
│  
