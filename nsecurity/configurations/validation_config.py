import os
from nsecurity import constants
from nsecurity.constants import *

class DataValidationConfig:
    def __init__(self, constant: constants):
        self.data_validation_dir = os.path.join(constant.ARTIFACT_DIR, constant.DATA_VALIDATION_DIR)
        self.valid_data_dir = os.path.join(self.data_validation_dir, constant.VALID_DATA_DIR)
        self.invalid_data_dir = os.path.join(self.data_validation_dir, constant.INVALID_DATA_DIR)
        self.valid_train_file_path = os.path.join(self.valid_data_dir, constant.TRAIN_FILE_NAME)
        self.valid_test_file_path = os.path.join(self.valid_data_dir, constant.TEST_FILE_NAME)
        self.invalid_train_file_path = os.path.join(self.invalid_data_dir, constant.TRAIN_FILE_NAME)
        self.invalid_test_file_path = os.path.join(self.invalid_data_dir, constant.TEST_FILE_NAME)
        self.drift_report_file_path = os.path.join(self.data_validation_dir, constant.DATA_VALIDATION_DRIFT_REPORT_DIR, constant.DATA_VALIDATION_DRIFT_FILE_NAME)
        