# AI Document Intelligence & Audit System

A production-grade AI/ML system for document comparison, multi-agent orchestration, and automated audit workflows. Built with RAG, LangChain, and Azure ML integration.

## Overview

This system provides:
- **RAG-based document comparison**: Compare contracts vs invoices, identify discrepancies
- **Multi-agent orchestration**: Coordinated agents for audit tasks and decision support
- **Transcription & NLP pipelines**: Customer interaction analysis and insights
- **Azure ML deployment**: Scalable, production-ready model serving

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

### Option 1: Next.js Dashboard (Recommended for Showcase)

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

### 🚀 Next.js Dashboard (NEW!)
- **Modern Web Application** - Beautiful, responsive UI with animations
- **Real-time Predictions** - Interactive churn prediction interface
- **Data Explorer** - Interactive visualizations with filters
- **Model Performance** - Comprehensive metrics dashboard
- **MLOps Monitoring** - Production monitoring and drift detection
- **Feature Analysis** - Feature importance visualization

### 📓 End-to-End MLOps Notebook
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

- **Production-ready**: Error handling, logging, monitoring
- **Scalable**: Designed for Azure ML deployment
- **Modular**: Reusable components across business units
- **Observable**: Metrics, logging, and experiment tracking
- **Extensible**: Easy to add new agents or workflows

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

## Expert Resources

For deep understanding of the system and interview preparation:

- **[EXPERT_FOCUS.md](EXPERT_FOCUS.md)** - Priority areas to master for expert-level expertise
- **[TECHNICAL_DECISIONS.md](TECHNICAL_DECISIONS.md)** - Design decisions and rationale
- **[INTERVIEW_PREP.md](INTERVIEW_PREP.md)** - Interview questions and answers

## License

MIT

