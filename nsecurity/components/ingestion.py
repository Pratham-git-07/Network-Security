import os
import numpy as np
import pandas as pd
from pathlib import Path

from nsecurity.configurations.ingestion_config import DataIngestionConfig
from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.entity.artifact_entity import DataIngestionArtifact
from nsecurity.logging.logger import logger
from nsecurity import constants
from dotenv import load_dotenv
from pymongo import MongoClient
from sklearn.model_selection import train_test_split

load_dotenv(Path(__file__).resolve().parents[2] / '.env')
mongo_URL = os.getenv('mongo_db_url')
if not mongo_URL:
    logger.info('MongoDB URL not found!')

class DataIngestion:
    def __init__(self, config: DataIngestionConfig):
        try:
            self.config = config       
        except Exception as e:
            raise NetworkSecurityException(e) from e

    def extract_data_from_mongoDB(self):
        try:
            logger.info('Extracting Data from MongoDB')

            self.mongo_client = MongoClient(mongo_URL)
            database_name = self.config.database_name
            collection_name = self.config.collection_name
            collection = self.mongo_client[database_name][collection_name]

            logger.info('Converting records to DataFrame')

            records = pd.DataFrame(list(collection.find()))
            print("DataFrame shape:", records.shape)

            if '_id' in records.columns:
                 records.drop(columns=['_id'], inplace=True)

            records.replace({'na' : np.nan}, inplace=True)

            logger.info('Extraction successfull!')

            logger.info(f'Database: {database_name}')
            logger.info(f"Collection: , {collection_name} ")
                
            return records
        
        except Exception as e:
            raise NetworkSecurityException(e) from e


    def export_to_feature_store(self, records):
        try:
            logger.info('Creating Feature store directory')

            fs_dir = Path(self.config.feature_store_file_path)
            fs_dir.parent.mkdir(parents=True, exist_ok=True)

            logger.info('Uploading Raw Dataset to Feature store directory')

            records.to_csv(self.config.feature_store_file_path, index = False, header = True)

            logger.info('Uploaded Raw Dataset successfully!')

        except Exception as e:
            raise NetworkSecurityException(e) from e

    def train_test_split(self, records):
        try:
            logger.info('Splitting dataset')

            logger.info(f're extracted: {len(records)}')
            

            train_set, test_set = train_test_split(records, test_size=self.config.train_test_split_ratio)

            logger.info('Creating Ingestion directories')

            train_dir = Path(self.config.train_file_path)
            os.makedirs(os.path.dirname(self.config.test_file_path), exist_ok=True)

            train_dir.parent.mkdir(parents=True, exist_ok=True)
            
            # Parents = True, creates the missing intermediate directories. Exist_ok = True, checks if the directory exists or not (but doesn't create one).
            # Path.mkdir makes the WHOLE path as a DIRECTORY. Means train.csv will be TREATED AS A DIRECTORY
            # Hence, train_dir.parent is used to create the directory route.


            logger.info('Uploading Training and Testing data')

            train_set.to_csv(self.config.train_file_path, index = False, header = True)
            test_set.to_csv(self.config.test_file_path, index = False, header = True)

            logger.info('Splitted data uploaded successfully!')

            
        except Exception as e:
                    raise NetworkSecurityException(e) from e


    def initiate_ingestion(self):
        try:
            records = self.extract_data_from_mongoDB()
            self.export_to_feature_store(records)
            self.train_test_split(records)

            logger.info('Data Ingestion successfull!')
            return DataIngestionArtifact(
                 test_file_path = self.config.test_file_path,
                 train_file_path = self.config.train_file_path
            )

        except Exception as e:
              raise NetworkSecurityException(e) from e