# MLOps Showcase Dashboard

Next.js UI for the churn MLOps showcase: prediction, data exploration, performance, features, and monitoring views.

## Run locally

```bash
npm install
npm run dev
```

Open http://localhost:3000

## Static export / GitHub Pages

Production builds use `output: 'export'` with `basePath` and `assetPrefix` set to `/MLOps_Dashboard` in `next.config.js` (must match the repository name).

A workflow lives at `.github/workflows/deploy-pages.yml`. It builds this app and uploads the `out/` artifact. **GitHub Pages is not live for this repository today** (`https://cdtalley.github.io/MLOps_Dashboard/` currently 404s). To publish:

1. Repo **Settings → Pages → Source: GitHub Actions**
2. Push to `main` (or run the workflow via `workflow_dispatch`)

Until Pages is enabled, use local `npm run dev` or another host (Vercel, Netlify, etc.). See `GITHUB_PAGES_SETUP.md`.

## Features

- Prediction form wired to `/api/predict` (dev) / client-side paths for static export
- Interactive charts (Plotly / Recharts)
- Responsive layout

## Project structure

```
nextjs-dashboard/
├── app/              # App Router pages and API routes
├── components/       # Shared React components
├── types/            # TypeScript declarations
└── package.json
```

## Troubleshooting

**Port 3000 in use**

```bash
npm run dev -- -p 3001
```

**Module errors**

```bash
rm -rf node_modules package-lock.json
npm install
```

## Related docs

- `GITHUB_PAGES_SETUP.md` — Pages deployment details
- `../NEXTJS_SETUP.md` — fuller setup notes
- `../QUICKSTART.md` — repo quick start
