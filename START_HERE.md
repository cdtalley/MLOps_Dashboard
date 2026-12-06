# 🚀 START HERE - Run Your Dashboard

## ⚡ Quick Start (3 Commands)

Open terminal in the `nextjs-dashboard` folder and run:

```bash
npm install
npm run dev
```

Then open: **http://localhost:3000**

---

## 📸 What You'll See

### Home Page
- Beautiful gradient background
- Animated metrics cards
- Feature showcase
- Smooth animations

### Predictor Page
- Interactive form
- Real-time predictions
- Animated gauge chart
- Recommendations

### Other Pages
- Data Explorer
- Performance Metrics
- Feature Analysis
- Monitoring Dashboard

---

## 🌐 Host on GitHub Pages

### Step 1: Push to GitHub
```bash
git add .
git commit -m "Add Next.js dashboard"
git push origin main
```

### Step 2: Enable GitHub Pages
1. Go to your repo on GitHub
2. Click **Settings** → **Pages**
3. Under "Source", select **GitHub Actions**
4. Save

### Step 3: Wait & Access
- GitHub will build automatically (~2 minutes)
- Your site: `https://cdtalley.github.io/MLOps_Dashboard/` (Pages serves the repo name, so set `basePath` and `assetPrefix` in `next.config` to `/MLOps_Dashboard` before deploying)

---

## 🎯 Demo Flow

1. **Home** - Show the beautiful landing page
2. **Predictor** - Enter data, get prediction
3. **Performance** - Show metrics
4. **Monitoring** - Show production dashboard

---

## ⚠️ Troubleshooting

**"npm: command not found"**
→ Install Node.js: https://nodejs.org

**"Module not found"**
```bash
cd nextjs-dashboard
rm -rf node_modules
npm install
```

**Port 3000 busy?**
```bash
npm run dev -- -p 3001
```

---

**That's it! Just `npm install` then `npm run dev` 🎉**


