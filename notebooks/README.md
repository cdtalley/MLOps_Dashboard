# End-to-End MLOps Showcase (Notebook Notes)

This directory documents the intended Telco churn MLOps notebook workflow. The notebook file `end_to_end_mlops_showcase.ipynb` is **not checked into this repository**. For an interactive UI today, use the Next.js app:

```bash
cd nextjs-dashboard && npm install && npm run dev
```

`scripts/create_notebook.py` is a stub helper, not a complete notebook generator.

## Intended workflow

When a notebook is added here, the target flow is:

1. **Data acquisition** — Telco Customer Churn (Kaggle) or a local CSV under `data/`
2. **Cleaning & preprocessing** — missing values, type fixes, duplicates
3. **EDA** — distributions, correlations, class balance
4. **Feature engineering** — interactions, groupings, service flags
5. **Model development** — multiple classifiers with MLflow tracking
6. **Evaluation** — comparison metrics, curves, feature importance
7. **MLOps hooks** — versioning, drift simulation, deployment prep

## Prerequisites

```bash
# from repo root
pip install -e ".[dev]"
# optional tracking / Azure
pip install -e ".[azure]"
```

### Kaggle API (optional)

1. Create a token at https://www.kaggle.com
2. Place `kaggle.json` in `~/.kaggle/` (Linux/Mac) or `%USERPROFILE%\.kaggle\` (Windows)
3. `chmod 600 ~/.kaggle/kaggle.json`

**Manual download**: https://www.kaggle.com/datasets/blastchar/telco-customer-churn  
Place the CSV at `data/WA_Fn-UseC_-Telco-Customer-Churn.csv` when you add that path.

## Related entry points that already exist

- Next.js dashboard: `nextjs-dashboard/`
- Prediction helper: `scripts/predict.py`
- Azure scoring stub: `azure_ml/score.py`
- Experiment tracking helper: `azure_ml/experiment_tracking.py`

## License

Part of this repository; see root `LICENSE` (MIT).
