# Deployment Guide

## Azure ML Deployment

### Prerequisites
- Azure subscription with an ML workspace
- Azure CLI installed and configured
- Environment variables set (copy `.env.example` to `.env`)
- Optional extras: `pip install -e ".[azure]"`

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
pip install -e ".[dev]"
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

## Next.js dashboard

```bash
cd nextjs-dashboard
npm install
npm run dev
```

For static hosting / GitHub Pages, see `nextjs-dashboard/GITHUB_PAGES_SETUP.md`. Pages is not enabled on this repository yet (Settings → Pages → GitHub Actions required).

## Databricks Integration

For Databricks processing, use the Databricks SQL connector:

```python
from databricks import sql

# Configure connection with workspace credentials
```

Databricks is an optional integration path; connector packages are not declared in the core `pyproject.toml` dependencies.
