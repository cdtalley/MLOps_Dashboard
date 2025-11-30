# 🚀 MLOps Showcase Dashboard - Plotly Dash & Voila

Professional interactive web applications showcasing the complete MLOps pipeline.

## Two Options Available

### Option 1: Plotly Dash Dashboard (Recommended)
A custom-built, professional dashboard with full control over design and functionality.

### Option 2: Voila (Notebook as Web App)
Convert your Jupyter notebook directly into an interactive web application.

## Quick Start

### Prerequisites
```bash
pip install -r requirements.txt
```

### Option 1: Launch Dash Dashboard

**Using launch script:**
```bash
python scripts/launch_dash.py
```

**Direct command:**
```bash
python dash_app.py
```

**Or:**
```bash
python -m dash_app
```

Dashboard opens at: `http://localhost:8050`

### Option 2: Launch Voila (Notebook Web App)

**Using launch script:**
```bash
python scripts/launch_voila.py
```

**Direct command:**
```bash
voila notebooks/end_to_end_mlops_showcase.ipynb --port=8866
```

Notebook web app opens at: `http://localhost:8866`

## Dash Dashboard Features

### Pages:
- **🏠 Home** - Overview and navigation
- **📈 Data Explorer** - Interactive data visualizations with filters
- **🤖 Model Predictor** - Real-time churn predictions
- **📊 Model Performance** - Comprehensive metrics
- **🔍 Feature Analysis** - Feature importance
- **📉 MLOps Monitoring** - Production monitoring

### Key Features:
- ✅ Real-time predictions with probability scores
- ✅ Interactive Plotly visualizations
- ✅ Filterable data exploration
- ✅ Beautiful gradient UI
- ✅ Responsive design
- ✅ Professional styling

## Voila Features

- ✅ Converts notebook directly to web app
- ✅ All notebook cells become interactive
- ✅ Preserves all visualizations
- ✅ No code changes needed
- ✅ Great for showcasing notebook work

## Customization

### Dash Dashboard
- Edit `dash_app.py` to customize layout
- Modify CSS in the `app.index_string`
- Add new callbacks for interactivity
- Customize colors and styling

### Voila
- Edit notebook cells directly
- Voila automatically renders them
- Use `ipywidgets` for interactivity
- Configure via `voila.json`

## Deployment

### Dash Dashboard

**Heroku:**
```bash
# Create Procfile
echo "web: gunicorn dash_app:server" > Procfile
git push heroku main
```

**Docker:**
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "dash_app.py"]
```

**Streamlit Cloud** (if you prefer):
- Not available for Dash, but Dash has its own deployment options

### Voila

**Binder:**
- Push to GitHub
- Create Binder link
- Voila runs automatically

**JupyterHub:**
- Install Voila extension
- Access notebooks as web apps

## Comparison

| Feature | Dash | Voila |
|---------|------|-------|
| Customization | High | Medium |
| Setup Time | Medium | Low |
| Best For | Custom dashboards | Notebook showcase |
| Interactivity | Full control | Notebook-based |
| Styling | Custom CSS | Notebook theme |

## Troubleshooting

### Dash Issues
- **Port in use**: Change port in `dash_app.py` (last line)
- **Import errors**: Ensure all dependencies installed
- **Model not found**: Run notebook first to train model

### Voila Issues
- **Notebook errors**: Fix errors in notebook first
- **Widgets not working**: Install `ipywidgets`
- **Styling**: Configure via `voila.json`

## Next Steps

1. **Try Both**: See which you prefer
2. **Customize**: Modify to your needs
3. **Deploy**: Share with others
4. **Enhance**: Add more features

## Support

- Dash docs: https://dash.plotly.com
- Voila docs: https://voila.readthedocs.io
- Plotly docs: https://plotly.com/python
