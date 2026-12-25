# MLOps Showcase Dashboard

The supported interactive UI is the **Next.js** app under `nextjs-dashboard/`.

## Quick Start

```bash
cd nextjs-dashboard
npm install
npm run dev
```

Open http://localhost:3000

Helper scripts from the repo root:

```bash
bash scripts/launch_nextjs.sh
# Windows: scripts\launch_nextjs.bat
```

## Pages

- **Home** — overview
- **Data Explorer** — interactive visualizations
- **Model Predictor** — churn scoring form (`/api/predict` in dev)
- **Model Performance** — metrics views
- **Feature Analysis** — feature importance views
- **MLOps Monitoring** — monitoring panels

## Other launch scripts (not wired)

These helpers exit with a clear error if their targets are missing:

| Script | Expected target | Status |
|--------|-----------------|--------|
| `scripts/launch_dash.py` | `dash_app.py` | Not in repo |
| `scripts/launch_dashboard.py` | `streamlit_app.py` | Not in repo |
| `scripts/launch_voila.py` | `notebooks/end_to_end_mlops_showcase.ipynb` | Not in repo |

Use the Next.js dashboard above.

## Deployment

- **Local / Node host**: `npm run dev` or `npm run build` + `npm start` (dev server path; production static export uses `output: 'export'`)
- **GitHub Pages**: workflow at `.github/workflows/deploy-pages.yml`; enable **Settings → Pages → GitHub Actions**. The Pages URL is not live until that setting is on (see `nextjs-dashboard/GITHUB_PAGES_SETUP.md`).
- **Vercel / Netlify**: import the repo and set the app root to `nextjs-dashboard`

## Related docs

- `NEXTJS_SETUP.md`
- `nextjs-dashboard/README.md`
- `QUICKSTART.md`
