import os
import numpy as np
import pandas as pd

from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.logging.logger import logger
from nsecurity import constants

from nsecurity.constants import *

class DataIngestionConfig:
    def __init__(self, constant: constants):
        self.constant = constant
        self.feature_store_file_path = os.path.join(constant.ARTIFACT_DIR, constant.FEATURE_STORE_DIR, constant.RAW_FILE_NAME)
        self.test_file_path :str = os.path.join(constant.ARTIFACT_DIR, constant.INGESTION_DIR_NAME, constant.TEST_FILE_NAME)
        self.train_file_path : str = os.path.join(constant.ARTIFACT_DIR, constant.INGESTION_DIR_NAME, constant.TRAIN_FILE_NAME)
        self.collection_name :str = constant.COLLECTION
        self.database_name :str = constant.DATABASE
        self.train_test_split_ratio :float = constant.TRAIN_TEST_SPLIT_RATIO
        self.train_file_name :str = constant.TRAIN_FILE_NAME
        self.test_file_name :str = constant.TEST_FILE_NAME