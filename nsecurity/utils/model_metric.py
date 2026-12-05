from nsecurity.exceptions.exception import NetworkSecurityException
from nsecurity.logging.logger import logger
from nsecurity.entity.artifact_entity import ClassificationMetricArtifact
from sklearn.model_selection import RandomizedSearchCV, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.base import clone
from sklearn.metrics import f1_score, precision_score, recall_score

def classification_metric_score(y_true, y_pred) -> ClassificationMetricArtifact:
    try:
        F1_Score = f1_score(y_true, y_pred)
        Precision_Score = precision_score(y_true, y_pred)
        Recall_Score = recall_score(y_true, y_pred)

        metrics = ClassificationMetricArtifact(F1_Score, Precision_Score, Recall_Score)

        return metrics
    
    except Exception as e:
        raise NetworkSecurityException(e) from e


def model_evaluation_per_fold(models : dict, param : dict, X_train, y_train, preprocessor):
    try:
        model_scores = {}
        best_estimators = {}

        logger.info('Crossvalidating model evaluation pipeline')

        for name, model in models.items():  
            model_pipeline = Pipeline(
                steps=[
                    ('preprocessor', clone(preprocessor)),
                    ('classifier', model)
                ])

            if name in param:
                rs = RandomizedSearchCV(
                    estimator = model_pipeline,
                    param_distributions = param[name],
                    scoring='f1',
                    cv = 5,
                    n_jobs = -1,
                    random_state = 42,
                    error_score = 'raise')

                rs.fit(X_train, y_train)

                model_scores[name] = rs.best_score_
                best_estimators[name] = rs.best_estimator_
                

            else:
                cv_score = cross_val_score(
                    model_pipeline,
                    X_train, y_train,
                    cv=5,
                    scoring='f1',
                    n_jobs= -1,
                    error_score='raise')
                                    

                model_pipeline.fit(X_train, y_train)

                model_scores[name] = cv_score.mean()
                best_estimators[name] = model_pipeline

        return best_estimators, model_scores
                
    except Exception as e:
        raise NetworkSecurityException(e) from e