# GitHub Pages Deployment Guide

Static export of the Next.js dashboard for GitHub Pages.

## Status

Pages is **not enabled** on this repository. The project URL would be:

`https://cdtalley.github.io/MLOps_Dashboard/`

That URL currently returns **404**. Enabling it is a repo **Settings → Pages** change (Source: GitHub Actions), not a code change.

## Automatic deployment

1. Enable Pages: **Settings → Pages → Source: GitHub Actions**
2. Ensure `.github/workflows/deploy-pages.yml` is on the default branch (repo root, not under `nextjs-dashboard/`)
3. Push to `main` or run the workflow manually (`workflow_dispatch`)
4. After a successful deploy, the site is served under `/MLOps_Dashboard`

`next.config.js` sets `basePath` and `assetPrefix` to `/MLOps_Dashboard` for production builds so asset paths match the Pages project URL.

## Manual build

```bash
cd nextjs-dashboard
npm ci
NODE_ENV=production npm run build
# Static files are in out/
```

## Important notes

- **API routes**: static export does not serve Next.js Route Handlers. Prefer client-side data or an external API for Pages hosting.
- **Base path**: if the repository is renamed, update `basePath` / `assetPrefix` in `next.config.js` to match.

## Local development

```bash
cd nextjs-dashboard
npm install
npm run dev
```

Visit http://localhost:3000 (no `basePath` in development).
