import os
from nsecurity import constants
from nsecurity.constants import *

class DataTrainerConfig:
    def __init__(self, constant: constants):
        self.trained_model_dir = os.path.join(constant.ARTIFACT_DIR, constant.MODEL_TRAINER_DIR)
        self.model_object = os.path.join(self.trained_model_dir, constant.MODEL_TRAINER_OBJECT_FILE_NAME)
        self.overfit_unferfit_threshold = constant.MODEL_TRAINER_OVERFITTING_AND_UNDERFITTING_THRESHOLD
        self.expected_score = constant.EXPECTED_ACCURACY