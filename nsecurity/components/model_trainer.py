from nsecurity.logging.logger import logger
from nsecurity.constants import *
from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.configurations.trainer_config import DataTrainerConfig
from nsecurity.entity.artifact_entity import DataTrainerArtifact, ClassificationMetricArtifact, DataTransformationArtifact, DataValidationArtifact
from nsecurity.utils.utils import save_object, load_object, load_numpy_array
from nsecurity.utils.model_metric import classification_metric_score, model_evaluation_per_fold
from sklearn.pipeline import Pipeline
import os
import mlflow
import numpy as np
import pickle
import pandas as pd
from pathlib import Path
from sklearn.model_selection import RandomizedSearchCV
from sklearn.ensemble import AdaBoostClassifier, RandomForestClassifier, GradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier


class DataTrainer:
    def __init__(self,
                 trainconfig: DataTrainerConfig,
                 transformartifact : DataTransformationArtifact,
                 validartifact: DataValidationArtifact):
        try:
            self.trainconfig = trainconfig
            self.transformartifact = transformartifact
            self.validartifact = validartifact
        except Exception as e:
            raise NetworkSecurityException(e) from e


    def model_selection(self, X_train, X_test, y_train, y_test, preprocessor_object):
        try:

            logger.info('Defining models and hyperparameters')
            models = {
                'AdaBoostClassifier' : AdaBoostClassifier(),
                'RandomForestClassifier' : RandomForestClassifier(verbose=1),
                'DecisionTreeClassifier' : DecisionTreeClassifier(),
                'SVC' : SVC(verbose = True),
                'GradientBoostClassifier' : GradientBoostingClassifier(verbose=1),
                'KNeighborsClassifier' : KNeighborsClassifier()
            }

            
            params = {
                "AdaBoost": {
                    "classifier__n_estimators": [50, 100, 150, 200, 250],
                    "classifier__learning_rate": [0.01, 0.05, 0.1, 0.5, 1.0]
                },

                "RandomForest": {
                    "classifier__n_estimators": [100, 200, 300, 400, 500],
                    "classifier__max_depth": [None, 5, 10, 15, 20, 30],
                    "classifier__min_samples_split": [2, 5, 10, 15],
                    "classifier__min_samples_leaf": [1, 2, 4, 8],
                    "classifier__max_features": ["sqrt", "log2", None],
                    "classifier__class_weight": [None, "balanced", "balanced_subsample"]
                },

                "DecisionTree": {
                    "classifier__criterion": ["gini", "entropy", "log_loss"],
                    "classifier__max_depth": [None, 5, 10, 15, 20, 30],
                    "classifier__min_samples_split": [2, 5, 10, 15],
                    "classifier__min_samples_leaf": [1, 2, 4, 8],
                    "classifier__class_weight": [None, "balanced"]
                },

                "SVC": {
                    "classifier__C": [0.01, 0.1, 1, 10, 100],
                    "classifier__kernel": ["linear", "rbf", "poly"],
                    "classifier__gamma": ["scale", "auto"],
                    "classifier__class_weight": [None, "balanced"]
                },

                "GradientBoosting": {
                    "classifier__n_estimators": [50, 100, 150, 200, 300],
                    "classifier__learning_rate": [0.01, 0.05, 0.1, 0.2],
                    "classifier__max_depth": [2, 3, 4, 5],
                    "classifier__min_samples_split": [2, 5, 10],
                    "classifier__min_samples_leaf": [1, 2, 4],
                    "classifier__subsample": [0.7, 0.8, 0.9, 1.0]
                },

                "KNeighbors": {
                    "classifier__n_neighbors": [3, 5, 7, 9, 11, 15, 21],
                    "classifier__weights": ["uniform", "distance"],
                    "classifier__algorithm": ["auto", "ball_tree", "kd_tree", "brute"],
                    "classifier__p": [1, 2]
                }
            }

            logger.info('Evaluating models')

            best_estimators, model_scores = model_evaluation_per_fold(models = models,
                                               param = params,
                                               X_train = X_train,
                                               y_train = y_train,
                                               preprocessor = preprocessor_object)
            
            logger.info('Model evaluation completed!')  
            
            return best_estimators, model_scores
                                               

        except Exception as e:
            raise NetworkSecurityException(e) from e


    def predict_data(self, X_train, X_test, best_model):
        try:
            y_train_pred = best_model.predict(X_train)
            y_test_pred = best_model.predict(X_test)

            logger.info('Data prediction successfull!')
            return y_train_pred, y_test_pred
        
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def track_mlflow(self, model, train_metric, test_metric):
        try:
            with mlflow.start_run():

                # Training metrics
                mlflow.log_metrics({
                'train_f1_score': train_metric.f1_score,
                'train_precision_score': train_metric.precision_score,
                'train_recall_score': train_metric.recall_score
                })

                # Testing metrics
                mlflow.log_metrics({
                    'test_f1_score': test_metric.f1_score,
                    'test_precision_score': test_metric.precision_score,
                    'test_recall_score': test_metric.recall_score
                })

                logger.info('Training and testing metrics logged successfully to MLflow!')

                mlflow.sklearn.log_model(model,
                                         name = 'Best Model',
                                         skops_trusted_types=["numpy.dtype","sklearn.tree._tree.Tree"])
                                                                                                                                              
                logger.info('Model logged succesfully to MLFLOW!')

        except Exception as e:
            raise NetworkSecurityException(e) from e
        

    def initiate_model_trainer(self) -> DataTrainerArtifact:
        try:
            
            preprocessor_file = load_object(self.transformartifact.preprocessor_file_path)
            train_file = pd.read_csv(self.validartifact.valid_train_file_path)
            test_file = pd.read_csv(self.validartifact.valid_test_file_path)

            X_train = train_file.drop(columns=['CLASS_LABEL', 'id'])
            X_test= test_file.drop(columns=['CLASS_LABEL', 'id'])
            y_train = train_file['CLASS_LABEL']
            y_test = test_file['CLASS_LABEL']

            logger.info('Model selection initiated')

            best_estimator, model_scores = self.model_selection(X_train = X_train,
                                              X_test = X_test,
                                              y_train = y_train,
                                              y_test = y_test,
                                              preprocessor_object = preprocessor_file)

            best_model_name = max(model_scores, key=model_scores.get)
            model_f1_score = model_scores[best_model_name]
            best_model = best_estimator[best_model_name]

            

            if model_f1_score < self.trainconfig.expected_score:
                logger.info('No best model found!')
                return best_model == False

            logger.info(f'Best Model : {best_model_name}')
            logger.info(f'Best model f1-Score : {model_f1_score}')

            if best_model:
                save_object(self.trainconfig.model_object, best_model)

            logger.info('Starting data prediction')

            y_train_pred, y_test_pred = self.predict_data(X_train= X_train, X_test = X_test, best_model = best_model)

            logger.info('Defining classification metrics for train and test data predictions')

            train_classification_metric = classification_metric_score(y_true = y_train,
                                                                      y_pred=y_train_pred)
            test_classification_metric = classification_metric_score(y_true=y_test,
                                                                     y_pred=y_test_pred)

            logger.info('Updating the metrics to MLFLOW!')

            self.track_mlflow(model=best_model,
                              train_metric=train_classification_metric,
                              test_metric=test_classification_metric)
            

            logger.info('Model training successfull!')

            return DataTrainerArtifact(
                train_metrics = train_classification_metric ,
                test_metrics = test_classification_metric,                    
                model_object = self.trainconfig.model_object)

        except Exception as e:
            raise NetworkSecurityException(e) from e