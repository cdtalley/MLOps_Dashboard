# 🚀 Run the Dashboard NOW

## Quick Start (Copy & Paste)

### Step 1: Install Node.js Dependencies
```bash
cd nextjs-dashboard
npm install
```

### Step 2: Start Development Server
```bash
npm run dev
```

### Step 3: Open Browser
Visit: **http://localhost:3000**

That's it! 🎉

---

## If You Get Errors

### "npm: command not found"
→ Install Node.js from https://nodejs.org

### "Module not found"
```bash
cd nextjs-dashboard
rm -rf node_modules package-lock.json
npm install
```

### "Model not found" (in Predictor page)
→ This is OK for now! The UI will still work, just predictions won't run until you train the model.

---

## For GitHub Pages Hosting

### 1. Push to GitHub
```bash
git add .
git commit -m "Add Next.js dashboard"
git push origin main
```

### 2. Enable GitHub Pages
- Go to repo Settings → Pages
- Source: GitHub Actions
- Save

### 3. Access Your Site
- URL: `https://cdtalley.github.io/MLOps_Dashboard/` (Pages serves the repo name, so set `basePath` and `assetPrefix` in `next.config` to `/MLOps_Dashboard` before deploying)
- Takes ~2 minutes to deploy

---

## What You'll See

- 🏠 **Home** - Beautiful landing page
- 📈 **Data Explorer** - Interactive charts
- 🤖 **Predictor** - Real-time predictions
- 📊 **Performance** - Model metrics
- 🔍 **Features** - Feature importance
- 📉 **Monitoring** - Production dashboard

---

**Just run `npm install` then `npm run dev` and you're good to go!** ✨


