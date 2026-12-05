from nsecurity.entity.artifact_entity import DataValidationArtifact, DataTransformationArtifact
from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.configurations.transformation_config import DataTransformationConfig
from nsecurity.logging.logger import logger
from nsecurity.constants import *
from sklearn.pipeline import Pipeline
from nsecurity.utils.utils import save_object, load_object, save_numpy_array, load_numpy_array
from sklearn.preprocessing import StandardScaler, OneHotEncoder, RobustScaler
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
import os
import numpy as np
import pandas as pd
from pathlib import Path

class DataTransformation:
    def __init__(self, validartifact: DataValidationArtifact, transformconfig: DataTransformationConfig):
        try:
            self.validartifact = validartifact
            self.transformconfig = transformconfig  
        except Exception as e:
            raise NetworkSecurityException(e) from e

    @staticmethod
    def read_datasets(file_path) -> pd.DataFrame:
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def feature_separation(self, train_data: pd.DataFrame, test_data: pd.DataFrame, target_column = TARGET_COLUMN):
        try:
            X_train = train_data.drop(columns=['CLASS_LABEL', 'id'])
            y_train = train_data[target_column]

            logger.info('Separation successfull for Train data!')

            X_test = test_data.drop(columns=['CLASS_LABEL', 'id'])
            y_test = test_data[target_column]

            logger.info('Separation successfull for Test data!')

            return X_train, X_test, y_train, y_test
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def preprocessor_object(self, x_train: pd.DataFrame):
        try:
            num_features = x_train.select_dtypes(include='number').columns.to_list()
            cat_features = x_train.select_dtypes(include= ['object', 'str', 'category']).columns.to_list()
            binary_features = [col for col in num_features if x_train[col].dropna().nunique == 2]

            logger.info('Separated features based on Dtypes')
            logger.info(f'Numerical features: {num_features}')
            logger.info(f'Categorical features: {cat_features}')
            logger.info(f'Binary features: {binary_features}')

            num_pipeline = Pipeline(
                steps=[
                    ('imputer', SimpleImputer(missing_values = np.nan, strategy='median')),
                    ('scaler', RobustScaler())
                ]
            )

            cat_pipeline = Pipeline(
                steps=[
                    ('imputer', SimpleImputer(missing_values=np.nan, strategy='most_frequent')),
                    ('encoder', OneHotEncoder(handle_unknown='ignore'))
                ]
            )

            logger.info('Building Preprocessor object')

            preprocessor = ColumnTransformer(
                transformers=[
                    ('num_features', num_pipeline, num_features),
                    ('cat_features', cat_pipeline, cat_features),
                    ('binary_features', 'passthrough', binary_features)
                ],
                remainder='drop'
            )
            logger.info('Preprocessor object built successfully')
            return preprocessor

        except Exception as e:
            raise NetworkSecurityException(e) from e


    def exporting_preprocessor_object(self, file_path, object):
        try:
            logger.info('Saving preprocessor object')
            save_object(file_path, object)
            logger.info('Pickle file created successfully!')
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def initiate_transformation(self) -> DataTransformationArtifact:
        try:
            logger.info('Reading validated datasets')
            train_set = DataTransformation.read_datasets(self.validartifact.valid_train_file_path)
            test_set = DataTransformation.read_datasets(self.validartifact.valid_test_file_path)

            logger.info('Performing independent and dependent feature separation')

            X_train, X_test, y_train, y_test = self.feature_separation(train_data=train_set, test_data=test_set, target_column=TARGET_COLUMN)

            preprocessor = self.preprocessor_object(x_train = X_train)

            self.exporting_preprocessor_object(file_path = self.transformconfig.transformed_object_path, object=preprocessor)


            logger.info('Data Transformation initiated')

            X_train_transformed = preprocessor.fit_transform(X_train)
            X_test_transformed = preprocessor.transform(X_test)

            logger.info('Creating Train and Test array')

            train_arr = np.c_[X_train_transformed, np.array(y_train)]
            test_arr = np.c_[X_test_transformed, np.array(y_test)]

            logger.info('Saving Train and Test array files')

            save_numpy_array(file_path = self.transformconfig.transformed_train_file_path, array=train_arr)
            save_numpy_array(file_path = self.transformconfig.transformed_test_file_path, array=test_arr)

            logger.info('Data Transformation successfull!')
            return DataTransformationArtifact(
                preprocessor_file_path = self.transformconfig.transformed_object_path,
                train_npy_file_path = X_train_transformed,
                test_npy_file_path = X_test_transformed
            )

        except Exception as e:
            raise NetworkSecurityException(e) from e
    
        
    