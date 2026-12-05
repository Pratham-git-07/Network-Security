import yaml
import pandas as pd
from pathlib import Path
from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.logging.logger import logger
from nsecurity import constants

project_root = Path(__file__).resolve().parents[1]

def generate_yaml_schema(yaml_file):
    try:
        logger.info("Starting YAML schema generation")
        rawdata_path = project_root / 'network_data'  / 'Phishing_Data.csv'
        df = pd.read_csv(rawdata_path)

        logger.info(f"Dataset loaded successfully: {df.shape}")

        schema = {
            'columns': 
            {column : str(dtype) for column, dtype in df.dtypes.items()},

            'numerical columns':
            df.select_dtypes(include='number').columns.tolist()
        }

        logger.info('Constructing YAML path')
        yaml_path = project_root / yaml_file
        yaml_path.parent.mkdir(parents = True, exist_ok = True)

        logger.info('Convering dict to YAML string')
        with open(yaml_file, 'w') as f:
            yaml.safe_dump(schema, f, sort_keys=False)

        logger.info(f"Schema generated successfully at: {yaml_path}")

    except Exception as e:
        raise NetworkSecurityException(e)

if __name__ == '__main__':
    generate_yaml_schema(yaml_file=constants.SCHEMA_FILE)