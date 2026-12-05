import os
from nsecurity import constants
from nsecurity.entity.artifact_entity import DataValidationArtifact
from nsecurity.constants import *

class DataTransformationConfig:
    def __init__(self, constant : constants):
        self.transformation_dir = os.path.join(constant.ARTIFACT_DIR, constant.TRANSFORMED_DIR)
        self.transformed_object_path = os.path.join(self.transformation_dir, constant.PREPROCESSOR_FILE_NAME)
        self.transformed_train_file_path = os.path.join(self.transformation_dir, constant.TRANSFORMED_TRAIN_FILE_NAME)
        self.transformed_test_file_path = os.path.join(self.transformation_dir, constant.TRANSFORMED_TEST_FILE_NAME)