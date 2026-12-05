from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.logging.logger import logger
from nsecurity import constants

from nsecurity.components.ingestion import DataIngestion
from nsecurity.components.validation import DataValidation
from nsecurity.components.transformation import DataTransformation
from nsecurity.components.model_trainer import DataTrainer

from nsecurity.entity.artifact_entity import (
    DataIngestionArtifact,
    DataValidationArtifact,
    DataTransformationArtifact,
    DataTrainerArtifact
)

from nsecurity.configurations.ingestion_config import DataIngestionConfig
from nsecurity.configurations.validation_config import DataValidationConfig
from nsecurity.configurations.transformation_config import DataTransformationConfig
from nsecurity.configurations.trainer_config import DataTrainerConfig


class Training_Pipeline:
    def __init__(self):
        pass

    def start_ingestion(self):
        try:
                
            ingestion = DataIngestion(config=DataIngestionConfig(constant=constants))
            data_ingestion_artifact = ingestion.initiate_ingestion()

            return data_ingestion_artifact
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def start_validation(self, data_ingestion_artifact : DataIngestionArtifact):
        try:
            validation = DataValidation(validconfig = DataValidationConfig(constant = constants),
                                        ingestionartifact = data_ingestion_artifact)

            data_validation_artifact = validation.initiate_data_validation()
            return data_validation_artifact

        except Exception as e:
            raise NetworkSecurityException(e) from e

    def start_transformation(self, data_validation_artifact : DataValidationArtifact):
        try:
            transformation = DataTransformation(validartifact = data_validation_artifact,
                                                transformconfig = DataTransformationConfig(constant = constants))

            data_transformation_artifact = transformation.initiate_transformation()
            return data_transformation_artifact

        except Exception as e:
            raise NetworkSecurityException(e) from e

    def start_model_training(self, data_transformation_artifact : DataTransformationArtifact, data_validatiaon_artifact : DataValidationArtifact):
        try:
            model_selection = DataTrainer(trainconfig = DataTrainerConfig(constant = constants),
                                          transformartifact = data_transformation_artifact,
                                          validartifact = data_validatiaon_artifact)

            model_training_artifact = model_selection.initiate_model_trainer()
            return model_training_artifact

        except Exception as e:
            raise NetworkSecurityException(e) from e

    def run_pipeline(self):
        ingestion_artifact = self.start_ingestion()
        validation_artifact = self.start_validation(ingestion_artifact)
        transformation_artifact = self.start_transformation(validation_artifact)
        model_artifact = self.start_model_training(transformation_artifact, validation_artifact)

        return  model_artifact

if __name__ == '__main__':
    output = Training_Pipeline()
    output.run_pipeline()
   

