# Quick Start Guide

Get the document-intelligence stack and Next.js MLOps dashboard running locally.

## Prerequisites

```bash
pip install -e ".[dev]"
```

Optional credentials (see `.env.example`):

```bash
cp .env.example .env
# set OPENAI_API_KEY and/or Azure variables as needed
```

## Option 1: Next.js dashboard (recommended UI)

```bash
cd nextjs-dashboard
npm install
npm run dev
```

Open http://localhost:3000

Pages:

- Home
- Data Explorer
- Model Predictor
- Model Performance
- Feature Analysis
- MLOps Monitoring

## Option 2: Document comparison CLI

```bash
python scripts/run_document_comparison.py \
  --contract path/to/contract.pdf \
  --invoice path/to/invoice.pdf
```

Full LLM-backed comparison needs `OPENAI_API_KEY` (or Azure OpenAI). Without credentials, unit tests still validate structure.

## Option 3: Multi-agent audit workflow

```bash
python scripts/run_audit_workflow.py --task audit_contract_compliance
```

## Option 4: MLflow UI (if you track experiments locally)

```bash
mlflow ui
# http://localhost:5000
```

Requires the optional Azure/MLflow extras when using Azure-backed tracking: `pip install -e ".[azure]"`.

## Tests

```bash
# Matches CI
python -m pytest tests/test_pipelines.py -q

# Full suite (needs editable install above)
python -m pytest tests/ -q
```

## Troubleshooting

### "Module not found"
Run `pip install -e ".[dev]"` from the repo root.

### Port already in use
```bash
cd nextjs-dashboard && npm run dev -- -p 3001
```

### GitHub Pages 404
There is no live Pages demo yet. Local `npm run dev` is the supported path. Enabling Pages requires **Settings → Pages → GitHub Actions**; see `nextjs-dashboard/GITHUB_PAGES_SETUP.md`.

## Related docs

- Main README: `README.md`
- Dashboard setup: `NEXTJS_SETUP.md`
- Notebook notes: `notebooks/README.md` (showcase `.ipynb` is not checked in)
