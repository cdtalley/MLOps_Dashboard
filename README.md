# AI Document Intelligence & Audit System

## In plain language

This is a document-intelligence layout: compare a contract with an invoice, then route the result through specialist steps. Parts of the pipeline call an LLM when credentials are present. Without them, the tests check structure and do not claim a model score.

Who it is for: someone reading Drake Talley's document-audit design.

How it works:

1. Text is split into chunks.
2. A comparator looks for mismatches between two documents.
3. Specialist steps attach a structured note.

Quickstart:

```bash
python -m venv .venv && source .venv/bin/activate
pip install pytest langchain-core langchain-openai
pytest tests/test_pipelines.py -q
```

Limits: a full comparison needs an API key. This repository does not ship a measured accuracy number.


Document intelligence and audit system: RAG-based contract-versus-invoice comparison, a coordinator with specialist audit agents, Azure ML deployment hooks, and a Next.js MLOps dashboard for a churn model.

## Overview

This system provides:
- **RAG-based document comparison**: Compare contracts vs invoices, identify discrepancies
- **Multi-agent orchestration**: Coordinated agents for audit tasks and decision support
- **Transcription & NLP pipelines**: Customer interaction analysis and insights
- **Azure ML deployment**: scoring script, experiment tracking and deployment configuration

## Architecture

```
├── rag_system/          # RAG components for document intelligence
├── agents/              # Multi-agent orchestration framework
├── pipelines/           # NLP and transcription pipelines
├── azure_ml/            # Azure ML deployment configs
├── monitoring/          # Observability and monitoring
└── config/              # Configuration management
```

## Quick Start

### Option 1: Next.js dashboard

```bash
# Install Python dependencies
pip install -r requirements.txt

# Train the model (run notebook)
jupyter notebook notebooks/end_to_end_mlops_showcase.ipynb

# Launch Next.js dashboard
cd nextjs-dashboard
npm install
npm run dev
```

Visit: **http://localhost:3000**

### Option 2: Jupyter Notebook

```bash
# Install dependencies
pip install -r requirements.txt

# Run notebook
jupyter notebook notebooks/end_to_end_mlops_showcase.ipynb
```

### Option 3: Original System

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export AZURE_ML_WORKSPACE_NAME="your-workspace"
export AZURE_ML_RESOURCE_GROUP="your-rg"
export OPENAI_API_KEY="your-key"

# Run document comparison
python -m rag_system.compare_documents --contract contract.pdf --invoice invoice.pdf

# Start multi-agent audit system
python -m agents.orchestrator --task audit_contract_compliance
```

## Features

### Next.js dashboard
- **Web application**: responsive Next.js UI
- **Predictions**: interactive churn scoring interface
- **Data Explorer** - Interactive visualizations with filters
- **Model performance**: metrics dashboard
- **MLOps monitoring**: drift and performance views
- **Feature Analysis** - Feature importance visualization

### End-to-End MLOps Notebook
- Complete workflow from raw data to insights
- 5 ML models trained and compared
- MLflow experiment tracking
- Interactive Plotly visualizations
- Production deployment preparation

### Document Comparison (RAG)
- Semantic similarity matching between contracts and invoices
- Discrepancy detection and highlighting
- Chunked processing for large documents
- Azure OpenAI integration

### Multi-Agent System
- Coordinator agent for task orchestration
- Specialized agents: DocumentAnalyzer, ComplianceChecker, RiskAssessor
- Agent communication and state management
- Audit workflow automation

### Azure Integration
- Azure ML model deployment
- Databricks integration for data processing
- MLflow experiment tracking
- Azure Storage for document management

## Project Structure

```
.
├── rag_system/          # RAG components for document intelligence
│   ├── document_comparator.py
│   ├── embedding_service.py
│   └── vector_store.py
├── agents/              # Multi-agent orchestration
│   ├── orchestrator.py
│   ├── base_agent.py
│   ├── document_analyzer.py
│   ├── compliance_checker.py
│   └── risk_assessor.py
├── azure_ml/           # Azure ML integration
│   ├── deployment.py
│   ├── experiment_tracking.py
│   └── score.py
├── pipelines/          # NLP and transcription
│   ├── transcription_pipeline.py
│   └── nlp_pipeline.py
├── monitoring/         # Observability
│   ├── metrics.py
│   └── logging_config.py
├── config/             # Configuration
├── examples/           # Usage examples
├── tests/              # Test suite
└── scripts/            # CLI tools
```

## Key Features

- **Error handling, structured logging and metrics** in `monitoring/`
- **Azure ML deployment** configuration in `azure_ml/`
- **Modular agents**: add a specialist by subclassing `base_agent.py`
- **Experiment tracking** with MLflow

## Development

```bash
# Setup
make setup-dev

# Run tests
make test

# Format code
make format

# Run examples
make run-examples
```

## Design documentation

- **[TECHNICAL_DECISIONS.md](TECHNICAL_DECISIONS.md)**: design decisions and rationale
- **[ARCHITECTURE.md](ARCHITECTURE.md)**: system architecture

## License

MIT

