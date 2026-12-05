from pathlib import Path
import pandas as pd
import os
import certifi
from pymongo import MongoClient
from dotenv import load_dotenv
from nsecurity.logging.logger import logger
from nsecurity.exceptions.exception import NetworkSecurityException

parent_root = Path(__file__).resolve().parents[2]
load_dotenv(parent_root / ".env")


class etlpipeline:
    def __init__(self):
        logger.info('Establishing MongoDB connection') 
        try:  
            mong_url = os.getenv("mongo_db_url")

            if not mong_url:
                raise ValueError("MongoDB URL not found!")
            
            self.client = MongoClient(mong_url, tlsCAFILE = certifi.where())

            logger.info('Verifying connection')

            self.client.admin.command('ping')

            self.database = self.client["NetworkSecurity"]
            self.collection = self.database["PhishingData"]

            logger.info("Mongo DB connection successfull")

        except Exception as e:
            raise NetworkSecurityException(f'Mongo DB connection failed: {e}') from e


    def csv_to_json(self, file_path):
        try:
            df = pd.read_csv(file_path)
            records = df.to_dict(orient = 'records')

            logger.info('CSV extraction successful')
            return records

        except Exception as e:
            raise NetworkSecurityException(f'CSV extraction failed: {e}')

    def insert_data_to_mongodb(self, records):
        try:
            if not records:
                logger.info("No records to insert")
                return 0
            result = self.collection.insert_many(records)
            logger.info(f'Inserted {len(result.inserted_ids)} records successfully.')

            return len(result.inserted_ids)
        except Exception as e:
            raise NetworkSecurityException(f'MongoDB insertion failed: {e}')

    def run(self, file_path):
        try:    
            records = self.csv_to_json(file_path)
            self.insert_data_to_mongodb(records=records)
        finally:
            self.client.close()

if __name__ == '__main__':
    file_path = parent_root / 'network_data' / 'Phishing_Data.csv'
    etl = etlpipeline()
    etl.run(file_path = file_path)

