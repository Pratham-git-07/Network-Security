from setuptools import setup, find_packages
from typing import List

def get_requirements(file_path)->List:
    try:
        with open(file_path, 'r') as f:
            return [line.strip() for line in f if '-e .' not in line]
    except FileNotFoundError:
        return []

setup(
    name = 'Netwrok Security',
    version = '0.0.1',
    author = 'Pratham',
    packages = find_packages(),
    install_requires = get_requirements('requirements.txt')
)