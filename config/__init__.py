"""Configuration management."""

import os
from pathlib import Path
from typing import Dict, Any
import yaml
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    # Azure
    azure_subscription_id: str = ""
    azure_ml_resource_group: str = ""
    azure_ml_workspace_name: str = ""
    azure_openai_deployment: str = "gpt-4"
    azure_embedding_deployment: str = "text-embedding-ada-002"
    
    # OpenAI
    openai_api_key: str = ""
    
    # Logging
    log_level: str = "INFO"
    log_file: str = "logs/app.log"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


def load_config(config_path: str = "config/config.yaml") -> Dict[str, Any]:
    """Load configuration from YAML file."""
    config_file = Path(config_path)
    
    if not config_file.exists():
        return {}
    
    with open(config_file, "r") as f:
        config = yaml.safe_load(f)
    
    # Substitute environment variables
    def substitute_env_vars(obj):
        if isinstance(obj, dict):
            return {k: substitute_env_vars(v) for k, v in obj.items()}
        elif isinstance(obj, str) and obj.startswith("${") and obj.endswith("}"):
            env_var = obj[2:-1]
            return os.getenv(env_var, obj)
        else:
            return obj
    
    return substitute_env_vars(config)


settings = Settings()

