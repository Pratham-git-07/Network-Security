# Network Security – Phishing Website Detection

An end-to-end Machine Learning project that detects phishing websites using engineered URL and website features. The project includes data ingestion, validation, transformation, model training, experiment tracking, and a FastAPI-based batch prediction interface.

## Project Overview

Phishing attacks use deceptive websites to steal sensitive information such as login credentials and financial details. This project uses supervised machine learning to classify websites into two categories:

- **0 – Legitimate**
- **1 – Phishing**

The model is trained on numerical features extracted from website URLs and website characteristics.

## Tech Stack

- **Programming:** Python
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Database:** MongoDB Atlas
- **Experiment Tracking:** MLflow
- **Backend:** FastAPI
- **Frontend:** HTML, Jinja2
- **Model Serialization:** Joblib
- **Version Control:** Git and GitHub

## Project Architecture

```text
Network Security/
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
│   │   ├── data_ingestion.py
│   │   ├── data_validation.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── configurations/
│   ├── database/
│   │   └── etl_pipeline.py
│   ├── entity/
│   ├── pipeline/
│   │   └── training_pipeline.py
│   └── utils/
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── app.py
├── requirements.txt
├── setup.py
├── .gitignore
└── README.md
```

## Machine Learning Pipeline

The project follows a modular machine learning pipeline.

### 1.ETL Pipeline

- Loads the dataset into MongoDB Atlas.

### 2. Data Ingestion

- Retrieves the stored data for model development.
- Splits the dataset into training and testing sets.

### 3. Data Validation

- Validates the dataset against a predefined YAML schema.
- Checks data consistency and feature structure.
- Uses statistical testing to identify potential data drift.

### 4. Data Transformation

- Performs necessary preprocessing.
- Prepares numerical features for model training.
- Ensures consistent transformations between training and inference.

### 5. Model Training

Multiple classification algorithms are evaluated, including:

- Random Forest
- Decision Tree
- AdaBoost
- Gradient Boosting
- Support Vector Classifier
- K-Nearest Neighbors

Hyperparameter tuning is performed using RandomizedSearchCV and cross-validation.

The best-performing model is saved as a serialized machine learning pipeline.

## Model Performance

The latest training run selected **Random Forest Classifier** as the best-performing model.

| Metric | Training | Testing |
|---|---:|---:|
| F1 Score | 1.0000 | 0.9841 |
| Precision | — | 0.9851 |
| Recall | — | 0.9832 |

*Results correspond to the latest recorded evaluation and may vary with changes to the dataset or training configuration.*

## Batch Prediction Using FastAPI

The project includes a FastAPI web interface for batch phishing detection.

### How it works

1. Upload a CSV file containing the expected engineered features.
2. The application loads the trained machine learning pipeline.
3. Input columns are validated and arranged in the expected order.
4. The model generates predictions for each record.
5. Predictions are appended to the original data as `predicted_class`.
6. Download the resulting CSV file.

### Run the application

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

Open the application:

```text
http://127.0.0.1:8000/
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

**Note:** The current application accepts CSV files containing engineered website features. Direct prediction from raw website URLs requires a separate URL feature-extraction module.

## Configuration

The project uses environment variables for sensitive configuration.

Create a `.env` file in the project root:

```env
MONGODB_URL=your_mongodb_connection_string
```

Configure your MongoDB Atlas connection before running the ETL and training pipelines.

Do not commit `.env` files or database credentials to version control.

## Running the Training Pipeline

First, execute the ETL pipeline to load the dataset into MongoDB.

Then execute:

```bash
python -m nsecurity.pipeline.training_pipeline
```

The pipeline performs ingestion, validation, transformation, model training, and model evaluation.

The selected model is saved under:

```text
Artifacts/trained/model.pkl
```

## Dataset

The project uses the *Phishing Dataset for Machine Learning* by Shashwat Tiwari.

The dataset contains engineered numerical features representing URL and website characteristics.

The target column is `CLASS_LABEL`:

- `0` – Legitimate
- `1` – Phishing

The original dataset is not included in this repository. Obtain the dataset separately and configure the project accordingly.

## Current Development Status

- [x] Exploratory Data Analysis
- [x] MongoDB Atlas integration
- [x] ETL pipeline
- [x] Data ingestion
- [x] Data validation and drift detection
- [x] Data transformation
- [x] Model training and evaluation
- [x] Hyperparameter tuning
- [x] Model serialization
- [x] FastAPI batch prediction interface
- [x] Remote MLflow tracking with DagsHub
- [ ] End-to-end application testing
- [ ] Raw URL feature extraction and URL-based prediction

## Future Improvements

- Implement automated feature extraction from raw URLs.
- Develop real-time URL-based phishing detection.
- Integrate remote experiment tracking using DagsHub.
- Improve deployment and monitoring workflows.
- Implement automated model retraining.

---

**Built as an end-to-end machine learning and MLOps project focused on phishing website detection.**
