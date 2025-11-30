"""MLflow integration for experiment tracking."""

import logging
import os
from typing import Dict, Any, Optional
import mlflow
from mlflow.tracking import MlflowClient

logger = logging.getLogger(__name__)


class MLflowTracker:
    """MLflow experiment tracking for Azure ML."""
    
    def __init__(
        self,
        tracking_uri: Optional[str] = None,
        experiment_name: str = "default"
    ):
        self.tracking_uri = tracking_uri or os.getenv(
            "MLFLOW_TRACKING_URI",
            "azureml://westus2.api.azureml.ms/mlflow/v1.0/subscriptions/{}/resourceGroups/{}/providers/Microsoft.MachineLearningServices/workspaces/{}".format(
                os.getenv("AZURE_SUBSCRIPTION_ID", ""),
                os.getenv("AZURE_ML_RESOURCE_GROUP", ""),
                os.getenv("AZURE_ML_WORKSPACE_NAME", "")
            )
        )
        
        mlflow.set_tracking_uri(self.tracking_uri)
        mlflow.set_experiment(experiment_name)
        self.client = MlflowClient(tracking_uri=self.tracking_uri)
        
        logger.info(f"Initialized MLflow tracker (experiment: {experiment_name})")
    
    def start_run(self, run_name: Optional[str] = None, **kwargs):
        """Start an MLflow run."""
        return mlflow.start_run(run_name=run_name, **kwargs)
    
    def log_params(self, params: Dict[str, Any]):
        """Log parameters."""
        mlflow.log_params(params)
        logger.debug(f"Logged parameters: {list(params.keys())}")
    
    def log_metrics(self, metrics: Dict[str, float], step: Optional[int] = None):
        """Log metrics."""
        mlflow.log_metrics(metrics, step=step)
        logger.debug(f"Logged metrics: {list(metrics.keys())}")
    
    def log_model(
        self,
        model,
        artifact_path: str,
        registered_model_name: Optional[str] = None
    ):
        """Log a model."""
        mlflow.log_model(model, artifact_path)
        if registered_model_name:
            mlflow.register_model(
                f"runs:/{mlflow.active_run().info.run_id}/{artifact_path}",
                registered_model_name
            )
    
    def log_artifact(self, local_path: str, artifact_path: Optional[str] = None):
        """Log an artifact."""
        mlflow.log_artifact(local_path, artifact_path)
    
    def end_run(self, status: str = "FINISHED"):
        """End the current run."""
        mlflow.end_run(status=status)
    
    def get_latest_model_version(self, model_name: str) -> Optional[int]:
        """Get latest model version."""
        try:
            latest = self.client.get_latest_versions(model_name, stages=["None"])
            if latest:
                return int(latest[0].version)
        except Exception as e:
            logger.warning(f"Could not get latest model version: {e}")
        return None

