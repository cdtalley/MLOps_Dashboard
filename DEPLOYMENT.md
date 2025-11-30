# Deployment Guide

## Azure ML Deployment

### Prerequisites
- Azure subscription with ML workspace
- Azure CLI installed and configured
- Required environment variables set (see `.env.example`)

### Steps

1. **Register Model**
```python
from azure_ml import AzureMLDeployment

deployment = AzureMLDeployment()
model = deployment.register_model(
    model_path="models/rag_model",
    model_name="document-comparison-model",
    description="RAG-based document comparison model"
)
```

2. **Create Environment**
```python
env = deployment.create_environment(
    name="rag-env",
    conda_dependencies="azure_ml/conda_env.yml"
)
```

3. **Deploy to Endpoint**
```python
deployment.deploy_model(
    model=model,
    endpoint_name="document-comparison-endpoint",
    environment=env,
    scoring_script="azure_ml/score.py"
)
```

### Testing Deployment
```python
import requests
import json

endpoint_uri = deployment.get_endpoint_scoring_uri("document-comparison-endpoint")
response = requests.post(
    endpoint_uri,
    json={"text": "sample document text"},
    headers={"Authorization": f"Bearer {api_key}"}
)
```

## Local Development

### Setup
```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your credentials
```

### Run Tests
```bash
pytest tests/ -v
```

### Run Examples
```bash
python examples/document_comparison_example.py
python examples/multi_agent_example.py
```

## Databricks Integration

For Databricks processing, use the Databricks SQL connector:

```python
from databricks import sql

connection = sql.connect(
    server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
    http_path=os.getenv("DATABRICKS_HTTP_PATH"),
    access_token=os.getenv("DATABRICKS_TOKEN")
)
```

## Monitoring

Metrics are collected via Prometheus and can be visualized in Azure Monitor or Grafana.

Enable monitoring:
```python
from monitoring import MetricsCollector

collector = MetricsCollector(use_prometheus=True)
collector.record_prediction("model_name", latency=0.5, confidence=0.9)
```

