# Next.js Dashboard Setup Guide

Modern Next.js (App Router) UI for the MLOps churn showcase: prediction, exploration, performance, features, and monitoring.

## Quick Start

### 1. Install dependencies

```bash
cd nextjs-dashboard
npm install
```

### 2. Launch dashboard

```bash
# from repo root
bash scripts/launch_nextjs.sh

# or
cd nextjs-dashboard
npm run dev
```

Open http://localhost:3000

## Project Structure

```
nextjs-dashboard/
├── app/
│   ├── page.tsx              # Home
│   ├── predictor/            # Prediction
│   ├── explorer/             # Data explorer
│   ├── performance/          # Performance metrics
│   ├── features/             # Feature analysis
│   ├── monitoring/           # Monitoring
│   ├── deployment/           # Deployment notes UI
│   └── api/                  # API routes (available in `next dev`, not on static Pages export)
├── components/               # Shared React components
└── types/                    # TypeScript declarations
```

## Features

### Pages

1. **Home** (`/`) — landing overview
2. **Data Explorer** (`/explorer`) — interactive visualizations
3. **Model Predictor** (`/predictor`) — churn prediction form
4. **Model Performance** (`/performance`) — metrics views
5. **Feature Analysis** (`/features`) — feature importance
6. **MLOps Monitoring** (`/monitoring`) — monitoring panels

### Key Components

- **Navigation** — sticky header
- **MetricCard** — metric display
- Charts via Plotly.js / Recharts

## API Integration

In development, the dashboard can call:

- `POST /api/predict` — prediction path (see `app/api/predict/route.ts` and `scripts/predict.py`)

Static GitHub Pages export does not serve Route Handlers; use an external API or client-only logic for that host.

## Customization

### Colors

Edit `tailwind.config.js`.

### Animations

Framer Motion in page/components.

### Styling

- Global: `app/globals.css`
- Utility classes: Tailwind CSS

## Deployment

### Local production-style static build

```bash
cd nextjs-dashboard
NODE_ENV=production npm run build
# output in out/
```

Production config sets `basePath` / `assetPrefix` to `/MLOps_Dashboard` for GitHub Pages project URLs.

### GitHub Pages

Workflow: `.github/workflows/deploy-pages.yml`. **Pages is not enabled yet** — enable **Settings → Pages → Source: GitHub Actions**. Details: `nextjs-dashboard/GITHUB_PAGES_SETUP.md`.

### Vercel / other Node hosts

Import the repo, set the project root to `nextjs-dashboard`. For non-Pages hosts you may want to clear `basePath` / `assetPrefix` in `next.config.js`.

## Environment Variables

Optional `nextjs-dashboard/.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:3000
PYTHON_PATH=/usr/bin/python3
```

## Troubleshooting

### Port already in use

```bash
npm run dev -- -p 3001
```

### Module not found

```bash
rm -rf node_modules package-lock.json
npm install
```

### Python script not found

Ensure `scripts/predict.py` exists when using the predict API path:

```bash
chmod +x scripts/predict.py
```

### Build errors

```bash
npm run build
```
