from dataclasses import dataclass

@dataclass
class DataIngestionArtifact:
    train_file_path : str
    test_file_path : str

@dataclass
class DataValidationArtifact:
    validation_status : bool
    valid_train_file_path : str
    valid_test_file_path : str
    invalid_train_file_path: str
    invalid_test_file_path: str
    drift_report_file_path : str

@dataclass
class DataTransformationArtifact:
    preprocessor_file_path : str
    train_npy_file_path : str
    test_npy_file_path : str

@dataclass
class ClassificationMetricArtifact:
    f1_score : float
    precision_score : float
    recall_score : float

@dataclass
class DataTrainerArtifact:
    train_metrics : ClassificationMetricArtifact
    test_metrics : ClassificationMetricArtifact
    model_object : str