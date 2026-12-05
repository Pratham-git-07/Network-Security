from nsecurity.components.ingestion import DataIngestion
from nsecurity.configurations.validation_config import DataValidationConfig
from nsecurity.entity.artifact_entity import DataIngestionArtifact, DataValidationArtifact
from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.logging.logger import logger
from nsecurity import constants
from nsecurity.utils.utils import write_yaml_file
import os
import numpy as np
import pandas as pd
from pathlib import Path
from nsecurity.utils.utils import read_yaml_file
from scipy.stats import ks_2samp ## TO CHECK THE DATA DRIFT

class DataValidation:
    def __init__(self, ingestionartifact: DataIngestionArtifact, validconfig: DataValidationConfig):
        try:
            self.ingestionartifact = ingestionartifact
            self.validconfig = validconfig
            self.schema_config = read_yaml_file(constants.SCHEMA_FILE)
        except Exception as e:
            raise NetworkSecurityException(e) from e

    @staticmethod
    def read_csv_files(file_path) -> pd.DataFrame:
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def validate_columns(self, dataframe: pd.DataFrame) -> bool:
        try:
            number_of_columns = len(self.schema_config['columns'])
            actual_columns = len(dataframe.columns)
            if number_of_columns == actual_columns:
                logger.info("Column validation successful!")
                return True
            logger.error('Column mismatch detected!')
            return False

        except Exception as e:
            raise NetworkSecurityException(e) from e

    def numerical_column_check(self, num_column, dataframe: pd.DataFrame) -> bool:
        try:
            for column in num_column:
                if column not in dataframe.columns and not pd.api.types.is_numeric_dtype(dataframe[column]):
                    logger.error('Numerical column validation failed!')
                    return False
                logger.info('Numerical column validation successfull!')
                return True
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def detect_data_drift(self, referece_df:pd.DataFrame, compare_df:pd.DataFrame, threshold = 0.05):
        try:
            drift_report = {}
            for column in referece_df.select_dtypes(include='number').columns.drop('CLASS_LABEL', errors='ignore'):
                result = ks_2samp(referece_df[column].dropna(), compare_df[column].dropna())
                drift_report[column] = {
                    'P Value' : float(result.pvalue),
                    'Drift Status' : bool(result.pvalue < threshold)
                }

            return drift_report
        except Exception as e:
            raise NetworkSecurityException(e) from e


    def upload_drift_report(self, content, file_path):
        try:
            logger.info('Creating Drift Report directory')
            drift_report_path = Path(file_path)
            drift_report_path.parent.mkdir(parents=True, exist_ok=True)

            logger.info('Writing drift report')
            write_yaml_file(file_path = drift_report_path, content = content)
            logger.info('Drift report created successfully!')
            
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def upload_datasets(self, train_df, test_df, train_path, test_path):
        try:
            Path(train_path).parent.mkdir(exist_ok=True)
            Path(test_path).parent.mkdir(exist_ok=True)

            train_df.to_csv(train_path, index = False)
            test_df.to_csv(test_path, index = False)
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def initiate_data_validation(self) -> DataValidationArtifact:
        try:
            logger.info('Reading csv files')
            train_df = self.read_csv_files(self.ingestionartifact.train_file_path)
            test_df = self.read_csv_files(self.ingestionartifact.test_file_path)


            logger.info('Performing schema validation')
            train_column_status = self.validate_columns(train_df)
            test_column_status = self.validate_columns(test_df)

            num_columns = self.schema_config['numerical_columns']
            train_numeric_status = self.numerical_column_check(num_column = num_columns, dataframe = train_df)
            test_numeric_status = self.numerical_column_check(num_column = num_columns, dataframe = test_df)

            logger.info('Detecting Drift')
            drift_report = self.detect_data_drift(referece_df=train_df, compare_df=test_df)

            self.upload_drift_report(content=drift_report, file_path= self.validconfig.drift_report_file_path)

            logger.info('Checking Validation Status...')

            drifted_features = sum(feature['Drift Status'] for feature in drift_report.values())
            total_features = len(drift_report)
            drift_share = drifted_features/total_features 
            drift_status = drift_share <= 0.20

            validation_status = all([train_column_status,
                                                 test_column_status,
                                                 train_numeric_status,
                                                 test_numeric_status,
                                                 drift_status])
            
            if validation_status:
                logger.info('Data Validation successfull!')

                self.upload_datasets(train_df=train_df,
                                     test_df=test_df,
                                     train_path=self.validconfig.valid_train_file_path,
                                     test_path=self.validconfig.valid_test_file_path)


                return DataValidationArtifact(
                    validation_status = validation_status,
                    valid_train_file_path = self.validconfig.valid_train_file_path,
                    valid_test_file_path = self.validconfig.valid_test_file_path,
                    drift_report_file_path = self.validconfig.drift_report_file_path,
                    invalid_train_file_path = None,
                    invalid_test_file_path = None
                )
            else:
                logger.error('Data Validation failed!')

                self.upload_datasets(train_df=train_df,
                                     test_df=test_df,
                                     train_path=self.validconfig.invalid_train_file_path,
                                     test_path=self.validconfig.invalid_test_file_path)

                logger.info('Invalid datasets uploaded!')

                return DataValidationArtifact(
                                    validation_status = validation_status,
                                    valid_train_file_path = None,
                                    valid_test_file_path = None,
                                    drift_report_file_path = self.validconfig.drift_report_file_path,
                                    invalid_train_file_path = self.validconfig.invalid_train_file_path,
                                    invalid_test_file_path = self.validconfig.invalid_test_file_path
                                )
        except Exception as e:
            raise NetworkSecurityException(e) from e