# AI Document Intelligence & Audit System

This system compares contracts against invoices and routes the findings through a multi-agent audit workflow. It surfaces mismatches in terms, amounts, and obligations before they become operational or compliance issues. Documents are chunked and embedded for retrieval; a comparator scores semantic overlap and flags discrepancies; specialist agents for document analysis, compliance, and risk attach structured notes. LLM steps run when API credentials are configured. The repository also includes Azure ML deployment hooks and a Next.js dashboard for an MLOps churn-scoring showcase.

## Overview

This system provides:
- **RAG-based document comparison**: Compare contracts vs invoices, identify discrepancies
- **Multi-agent orchestration**: Coordinated agents for audit tasks and decision support
- **Transcription & NLP pipelines**: Customer interaction analysis and insights
- **Azure ML deployment**: scoring script, experiment tracking and deployment configuration
- **Next.js MLOps dashboard**: interactive churn scoring, exploration, and monitoring UI

## Architecture

```
├── rag_system/          # RAG components for document intelligence
├── agents/              # Multi-agent orchestration framework
├── pipelines/           # NLP and transcription pipelines
├── azure_ml/            # Azure ML deployment configs
├── monitoring/          # Observability and monitoring
├── nextjs-dashboard/    # Next.js MLOps showcase UI
└── config/              # Configuration management
```

## Quick Start

### Option 1: Next.js dashboard

```bash
# Install Python package (editable, with test extras)
pip install -e ".[dev]"

# Launch Next.js dashboard
cd nextjs-dashboard
npm install
npm run dev
```

Visit: **http://localhost:3000**

### Option 2: Document comparison CLI

```bash
pip install -e ".[dev]"

# Optional: LLM-backed comparison needs credentials
export OPENAI_API_KEY="your-key"
# or configure Azure OpenAI via .env (see .env.example)

python scripts/run_document_comparison.py \
  --contract path/to/contract.pdf \
  --invoice path/to/invoice.pdf
```

### Option 3: Multi-agent audit workflow

```bash
pip install -e ".[dev]"
export OPENAI_API_KEY="your-key"

python scripts/run_audit_workflow.py --task audit_contract_compliance
```

## Features

### Next.js dashboard
- Responsive Next.js UI for the churn MLOps showcase
- Interactive prediction interface
- Data explorer with filterable visualizations
- Model performance and feature views
- Drift and monitoring panels

### Document Comparison (RAG)
- Semantic similarity matching between contracts and invoices
- Discrepancy detection and highlighting
- Chunked processing for large documents
- Azure OpenAI or local embedding fallbacks

### Multi-Agent System
- Coordinator agent for task orchestration
- Specialized agents: DocumentAnalyzer, ComplianceChecker, RiskAssessor
- Agent communication and state management
- Audit workflow automation

### Azure Integration
- Azure ML model deployment helpers
- MLflow experiment tracking hooks
- Scoring script for endpoint deployment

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
├── azure_ml/            # Azure ML integration
│   ├── deployment.py
│   ├── experiment_tracking.py
│   └── score.py
├── pipelines/           # NLP and transcription
│   ├── transcription_pipeline.py
│   └── nlp_pipeline.py
├── monitoring/          # Observability
│   ├── metrics.py
│   └── logging_config.py
├── nextjs-dashboard/    # Next.js MLOps showcase
├── config/              # Configuration
├── examples/            # Usage examples
├── tests/               # Test suite
├── scripts/             # CLI tools
└── notebooks/           # Notebook notes (see notebooks/README.md)
```

## Key Features

- **Error handling, structured logging and metrics** in `monitoring/`
- **Azure ML deployment** configuration in `azure_ml/`
- **Modular agents**: add a specialist by subclassing `base_agent.py`
- **Experiment tracking** with MLflow hooks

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

CI runs `pytest tests/test_pipelines.py`. Locally, `pip install -e ".[dev]"` then `pytest tests/` covers the full suite.

## Design documentation

- **[TECHNICAL_DECISIONS.md](TECHNICAL_DECISIONS.md)**: design decisions and rationale
- **[ARCHITECTURE.md](ARCHITECTURE.md)**: system architecture
- **[NEXTJS_SETUP.md](NEXTJS_SETUP.md)**: dashboard setup
- **[DEPLOYMENT.md](DEPLOYMENT.md)**: Azure ML and local deployment notes

## License

MIT
