import yaml
import pickle
import os
import dill
from pathlib import Path
import numpy as np
import pandas as pd
from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.logging.logger import logger


def read_yaml_file(file_path:str) -> dict:
    try:
        logger.info('Reading YAML file')
        with open(file_path, 'rb') as yf:
            loaded_yaml =  yaml.safe_load(yf)
            logger.info('YAML file loaded successfully!')
            return loaded_yaml

    except Exception as e:
        raise NetworkSecurityException(e) from e

def write_yaml_file(file_path:str, content):
    try:
        with open(file_path, 'w') as drf:
            yaml.safe_dump(content, drf, sort_keys=False)
    except Exception as e:
        raise NetworkSecurityException(e) from e


def save_object(file_path : str, obj : object):
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok= True)
        with open(file_path, 'wb') as pklf:
            pickle.dump(obj, pklf)
    except Exception as e:
        raise NetworkSecurityException(e) from e

def load_object(file_path : str):
    try:
        if not os.path.exists(file_path):
            raise Exception(f'The file path: {file_path} doesnot exist')
        with open(file_path, 'rb') as file:
            return dill.load(file)
    except Exception as e:
        raise NetworkSecurityException(e) from e

def save_numpy_array(file_path :str, array :np.array):
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'wb') as npf:
            np.save(npf, array)
    except Exception as e:
        raise NetworkSecurityException(e) from e

def load_numpy_array(file_path: str):
    try:
        if not os.path.exists(file_path):
            raise Exception(f'The file path: {file_path} doesnot exist')
        with open(file_path, 'rb') as file:
            return np.load(file)
    except Exception as e:
        raise NetworkSecurityException(e) from e