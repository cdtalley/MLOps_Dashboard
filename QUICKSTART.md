# 🚀 Quick Start Guide - MLOps Showcase

Get up and running with the complete MLOps showcase in minutes!

## Prerequisites

```bash
# Install all dependencies
pip install -r requirements.txt
```

## Option 1: Interactive Dashboard (Recommended for Showcase)

### Step 1: Train the Model
```bash
# Launch Jupyter Notebook
jupyter notebook notebooks/end_to_end_mlops_showcase.ipynb

# Run all cells (Cell → Run All)
# This will create model artifacts in artifacts/ directory
```

### Step 2: Launch Dashboard
```bash
# Option A: Using launch script
python scripts/launch_dashboard.py

# Option B: Direct Streamlit command
streamlit run streamlit_app.py
```

### Step 3: Explore!
- Dashboard opens at `http://localhost:8501`
- Navigate through different pages:
  - 📈 Data Explorer
  - 🤖 Model Predictor
  - 📊 Model Performance
  - 🔍 Feature Analysis
  - 📉 MLOps Monitoring

## Option 2: Jupyter Notebook Only

```bash
# Launch notebook
jupyter notebook notebooks/end_to_end_mlops_showcase.ipynb

# Or use JupyterLab
jupyter lab notebooks/end_to_end_mlops_showcase.ipynb
```

## Option 3: MLflow UI (Experiment Tracking)

```bash
# Start MLflow UI
mlflow ui

# Access at http://localhost:5000
# View all experiments, runs, and model versions
```

## Dataset Setup

### Automatic (Kaggle API)
1. Get Kaggle API token from https://www.kaggle.com/account
2. Place `kaggle.json` in `~/.kaggle/` (Linux/Mac) or `C:\Users\<user>\.kaggle\` (Windows)
3. Run notebook - it will download automatically

### Manual Download
1. Download from: https://www.kaggle.com/datasets/blastchar/telco-customer-churn
2. Place CSV in `data/WA_Fn-UseC_-Telco-Customer-Churn.csv`

## What You'll See

### Dashboard Features
- ✅ Real-time churn predictions
- ✅ Interactive data visualizations
- ✅ Model performance metrics
- ✅ Feature importance analysis
- ✅ Production monitoring simulation

### Notebook Features
- ✅ Complete data pipeline
- ✅ 5 ML models trained and compared
- ✅ MLflow experiment tracking
- ✅ Interactive Plotly visualizations
- ✅ Business insights generation

## Troubleshooting

### "Model not found"
→ Run the notebook first to train the model

### "Data not found"
→ Download dataset (see Dataset Setup above)

### Port already in use
→ Use different port: `streamlit run streamlit_app.py --server.port 8502`

## Next Steps

1. **Explore the Dashboard**: Try different filters and predictions
2. **Review the Notebook**: Understand the complete workflow
3. **Check MLflow**: View experiment tracking
4. **Customize**: Modify visualizations or add features

## File Structure

```
MLOps/
├── streamlit_app.py              # Interactive dashboard
├── notebooks/
│   └── end_to_end_mlops_showcase.ipynb  # Complete workflow
├── artifacts/                    # Model files (created after training)
├── data/                        # Dataset directory
└── scripts/
    └── launch_dashboard.py      # Launch helper
```

## Support

- Dashboard README: `DASHBOARD_README.md`
- Notebook README: `notebooks/README.md`
- Main README: `README.md`

Happy exploring! 🎉



