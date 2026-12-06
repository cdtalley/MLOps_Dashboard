# 🚀 MLOps Showcase Dashboard

A stunning Next.js dashboard showcasing your complete MLOps pipeline.

## 🏃 Run It Now!

```bash
# 1. Install dependencies (first time only)
npm install

# 2. Start development server
npm run dev
```

**Open:** http://localhost:3000

## 📦 For GitHub Pages Hosting

### Automatic Deployment (Easiest)

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Add dashboard"
   git push
   ```

2. **Enable GitHub Pages:**
   - Go to repo → Settings → Pages
   - Source: **GitHub Actions**
   - Save

3. **Access your site:**
   - URL: `https://cdtalley.github.io/MLOps_Dashboard/` (Pages serves the repo name, so set `basePath` and `assetPrefix` in `next.config` to `/MLOps_Dashboard` before deploying)
   - Takes ~2 minutes to deploy

### Manual Build

```bash
npm run build
# Upload 'out' folder to GitHub Pages
```

## 🎨 Features

- ✨ Beautiful gradient UI
- 🎯 Real-time predictions
- 📊 Interactive charts
- 📱 Fully responsive
- ⚡ Fast & optimized

## 📁 Project Structure

```
nextjs-dashboard/
├── app/              # Pages
├── components/       # React components
├── public/           # Static assets
└── package.json      # Dependencies
```

## 🛠️ Troubleshooting

**Port 3000 in use?**
```bash
# Change port
npm run dev -- -p 3001
```

**Module errors?**
```bash
rm -rf node_modules package-lock.json
npm install
```

## 📚 More Info

- See `GITHUB_PAGES_SETUP.md` for deployment details
- See `../QUICKSTART.md` for the quick start guide

---

**Ready to showcase! 🎉**
