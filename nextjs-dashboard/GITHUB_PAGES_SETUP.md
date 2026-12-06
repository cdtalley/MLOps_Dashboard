# GitHub Pages Deployment Guide

## Quick Setup for GitHub Pages

### Option 1: Automatic Deployment (Recommended)

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Add Next.js dashboard"
   git push origin main
   ```

2. **Enable GitHub Pages:**
   - Go to your repo → Settings → Pages
   - Source: GitHub Actions
   - The workflow will automatically deploy

3. **Access your site:**
   - URL: `https://cdtalley.github.io/MLOps_Dashboard/` (Pages serves the repo name, so set `basePath` and `assetPrefix` in `next.config` to `/MLOps_Dashboard` before deploying)

### Option 2: Manual Build & Deploy

```bash
cd nextjs-dashboard

# Build static site
npm run build

# The 'out' folder contains static files
# Copy contents to gh-pages branch or use GitHub Actions
```

## Important Notes

- **Base Path**: The config uses `/MLOps` as base path
- **Update if needed**: Change `basePath` in `next.config.js` to match your repo name
- **API Routes**: Won't work on static export - use external API or convert to client-side

## Local Development

```bash
cd nextjs-dashboard
npm install
npm run dev
```

Visit: http://localhost:3000

## Troubleshooting

### 404 Errors
- Ensure `basePath` in `next.config.js` matches your repo name
- Check GitHub Pages settings

### Build Errors
- Ensure all dependencies are in `package.json`
- Check Node.js version (18+)

### API Not Working
- Static export doesn't support API routes
- Use external API or client-side only calls


