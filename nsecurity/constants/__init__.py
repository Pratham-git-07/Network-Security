import os
from pathlib import Path


## INGESTION COMMON VARIABLES:

PIPELINE_NAME :str = 'nsecurity'
ARTIFACT_DIR : str = 'Artifacts'

FEATURE_STORE_DIR : str = 'feature_store'
INGESTION_DIR_NAME : str = 'ingested_data'


DATABASE = 'NetworkSecurity'
COLLECTION = 'PhishingData'


RAW_FILE_NAME :str = 'raw_phshing_data.csv'
TRAIN_FILE_NAME : str = 'train.csv'
TEST_FILE_NAME : str = 'test.csv' 
TRAIN_TEST_SPLIT_RATIO : float = 0.2


TARGET_COLUMN = 'CLASS_LABEL'


## VALIDATION COMMON VARIABLES:

DATA_VALIDATION_DIR: str = 'data_validation'
VALID_DATA_DIR : str = 'validated'
INVALID_DATA_DIR : str = 'invalid'
DATA_VALIDATION_DRIFT_REPORT_DIR : str = 'drift_report'
DATA_VALIDATION_DRIFT_FILE_NAME :str = 'report.yaml'


## SCHEMA FILE PATH
SCHEMA_FILE = os.path.join('data_schema', 'schema.yaml')


## TRANSFORMATION COMMON VARIABLES
TRANSFORMED_DIR : str = 'transformed_object'
PREPROCESSOR_FILE_NAME : str = 'preprocessor.pkl'
TRANSFORMED_TRAIN_FILE_NAME : str = 'train.npy'
TRANSFORMED_TEST_FILE_NAME : str = 'test.npy'


## TRAINER COMMON VARIABLES
MODEL_TRAINER_DIR : str = 'trained'
MODEL_TRAINER_OBJECT_FILE_NAME:str = 'model.pkl'
EXPECTED_ACCURACY : float = 0.70
MODEL_TRAINER_OVERFITTING_AND_UNDERFITTING_THRESHOLD : float = 0.05
