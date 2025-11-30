"""Azure ML model deployment configuration."""

import logging
import os
from typing import Dict, Any, Optional
from pathlib import Path

from azure.ai.ml import MLClient
from azure.ai.ml.entities import (
    Model,
    Environment,
    ManagedOnlineEndpoint,
    ManagedOnlineDeployment,
    CodeConfiguration
)
from azure.identity import DefaultAzureCredential

logger = logging.getLogger(__name__)


class AzureMLDeployment:
    """Handles Azure ML model deployment."""
    
    def __init__(
        self,
        subscription_id: Optional[str] = None,
        resource_group: Optional[str] = None,
        workspace_name: Optional[str] = None
    ):
        self.subscription_id = subscription_id or os.getenv("AZURE_SUBSCRIPTION_ID")
        self.resource_group = resource_group or os.getenv("AZURE_ML_RESOURCE_GROUP")
        self.workspace_name = workspace_name or os.getenv("AZURE_ML_WORKSPACE_NAME")
        
        if not all([self.subscription_id, self.resource_group, self.workspace_name]):
            raise ValueError("Azure ML credentials not configured")
        
        self.credential = DefaultAzureCredential()
        self.ml_client = MLClient(
            credential=self.credential,
            subscription_id=self.subscription_id,
            resource_group=self.resource_group,
            workspace_name=self.workspace_name
        )
        
        logger.info(f"Initialized Azure ML client for workspace: {self.workspace_name}")
    
    def register_model(
        self,
        model_path: str,
        model_name: str,
        description: str = "",
        tags: Optional[Dict[str, str]] = None
    ) -> Model:
        """Register a model in Azure ML."""
        model = Model(
            path=model_path,
            name=model_name,
            description=description,
            tags=tags or {}
        )
        
        registered_model = self.ml_client.models.create_or_update(model)
        logger.info(f"Registered model: {model_name} (version: {registered_model.version})")
        return registered_model
    
    def create_environment(
        self,
        name: str,
        conda_dependencies: Optional[str] = None,
        docker_image: Optional[str] = None
    ) -> Environment:
        """Create or get Azure ML environment."""
        if conda_dependencies:
            env = Environment(
                name=name,
                conda_file=conda_dependencies
            )
        elif docker_image:
            env = Environment(
                name=name,
                docker=Environment.DockerImage(image=docker_image)
            )
        else:
            # Default environment
            env = Environment(
                name=name,
                conda_file="azure_ml/conda_env.yml"
            )
        
        environment = self.ml_client.environments.create_or_update(env)
        logger.info(f"Created environment: {name}")
        return environment
    
    def deploy_model(
        self,
        model: Model,
        endpoint_name: str,
        environment: Environment,
        code_path: str = ".",
        scoring_script: str = "score.py",
        instance_type: str = "Standard_DS2_v2",
        instance_count: int = 1
    ) -> ManagedOnlineDeployment:
        """Deploy model to managed online endpoint."""
        # Create endpoint if it doesn't exist
        endpoint = ManagedOnlineEndpoint(
            name=endpoint_name,
            description=f"Endpoint for {model.name}",
            auth_mode="key"
        )
        
        try:
            endpoint = self.ml_client.online_endpoints.create_or_update(endpoint)
            logger.info(f"Created/updated endpoint: {endpoint_name}")
        except Exception as e:
            logger.warning(f"Endpoint creation issue: {e}")
            # Try to get existing endpoint
            endpoint = self.ml_client.online_endpoints.get(endpoint_name)
        
        # Create deployment
        deployment = ManagedOnlineDeployment(
            name=f"{model.name}-deployment",
            endpoint_name=endpoint_name,
            model=model,
            environment=environment,
            code_configuration=CodeConfiguration(
                code=code_path,
                scoring_script=scoring_script
            ),
            instance_type=instance_type,
            instance_count=instance_count
        )
        
        deployment = self.ml_client.online_deployments.begin_create_or_update(
            deployment
        ).result()
        
        # Set as default
        self.ml_client.online_endpoints.begin_update(
            endpoint_name,
            deployment={deployment.name: {"default": True}}
        )
        
        logger.info(f"Deployed model {model.name} to endpoint {endpoint_name}")
        return deployment
    
    def get_endpoint_scoring_uri(self, endpoint_name: str) -> str:
        """Get scoring URI for endpoint."""
        endpoint = self.ml_client.online_endpoints.get(endpoint_name)
        return endpoint.scoring_uri
    
    def delete_endpoint(self, endpoint_name: str, delete_deployments: bool = True):
        """Delete an endpoint."""
        self.ml_client.online_endpoints.begin_delete(
            endpoint_name,
            delete_deployments=delete_deployments
        )
        logger.info(f"Deleted endpoint: {endpoint_name}")

