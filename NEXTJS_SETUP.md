# 🚀 Next.js Dashboard Setup Guide

## Overview

A stunning, modern Next.js dashboard showcasing your complete MLOps pipeline with:
- ✨ Beautiful gradient UI with glassmorphism effects
- 🎨 Smooth Framer Motion animations
- 📊 Interactive Plotly visualizations
- ⚡ Real-time predictions via API
- 📱 Fully responsive design
- 🚀 Production-ready deployment

## Quick Start

### 1. Install Dependencies

```bash
cd nextjs-dashboard
npm install
```

### 2. Train the Model (if not done)

```bash
# Run the notebook to create model artifacts
jupyter notebook notebooks/end_to_end_mlops_showcase.ipynb
# Run all cells
```

### 3. Launch Dashboard

**Windows:**
```bash
scripts\launch_nextjs.bat
```

**Mac/Linux:**
```bash
bash scripts/launch_nextjs.sh
```

**Or manually:**
```bash
cd nextjs-dashboard
npm run dev
```

Open [http://localhost:3000](http://localhost:3000)

## Project Structure

```
nextjs-dashboard/
├── app/
│   ├── page.tsx              # Home page
│   ├── predictor/            # Prediction page
│   ├── explorer/             # Data explorer
│   ├── performance/          # Performance metrics
│   ├── features/             # Feature analysis
│   ├── monitoring/           # Monitoring dashboard
│   └── api/                  # API routes
├── components/               # React components
│   ├── Navigation.tsx
│   └── MetricCard.tsx
├── public/                   # Static assets
└── styles/                   # Global styles
```

## Features

### Pages

1. **Home** (`/`) - Beautiful landing page with metrics
2. **Data Explorer** (`/explorer`) - Interactive data visualizations
3. **Model Predictor** (`/predictor`) - Real-time churn predictions
4. **Model Performance** (`/performance`) - Comprehensive metrics
5. **Feature Analysis** (`/features`) - Feature importance
6. **MLOps Monitoring** (`/monitoring`) - Production monitoring

### Key Components

- **Navigation** - Sticky header with smooth transitions
- **MetricCard** - Animated metric display cards
- **Charts** - Plotly.js integration for advanced visualizations
- **Forms** - Interactive prediction forms with real-time updates

## API Integration

The dashboard calls Python scripts via API routes:

- `POST /api/predict` - Makes predictions using trained model
- `GET /api/metrics` - Retrieves model performance metrics
- `GET /api/data` - Gets dataset information

## Customization

### Colors

Edit `tailwind.config.js`:

```js
colors: {
  primary: {
    // Your colors
  }
}
```

### Animations

Modify Framer Motion in components:

```tsx
<motion.div
  initial={{ opacity: 0 }}
  animate={{ opacity: 1 }}
  transition={{ duration: 0.5 }}
>
```

### Styling

- Global styles: `app/globals.css`
- Component styles: Tailwind CSS classes
- Custom CSS: Add to `globals.css`

## Deployment

### Vercel (Recommended - One Click)

1. Push to GitHub
2. Import project in Vercel
3. Deploy automatically

### Docker

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

### Other Platforms

- **Netlify**: Connect GitHub repo
- **AWS Amplify**: Connect repository  
- **Railway**: Deploy with one click
- **Heroku**: Use Node.js buildpack

## Environment Variables

Create `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:3000
PYTHON_PATH=/usr/bin/python3
```

## Performance

- ✅ Server-side rendering
- ✅ Image optimization
- ✅ Code splitting
- ✅ Lazy loading
- ✅ Optimized bundle size

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Troubleshooting

### Port Already in Use
Change port in `package.json`:
```json
"dev": "next dev -p 3001"
```

### Module Not Found
```bash
rm -rf node_modules package-lock.json
npm install
```

### Python Script Not Found
Ensure `scripts/predict.py` exists and is executable:
```bash
chmod +x scripts/predict.py
```

### Build Errors
```bash
npm run build
# Check for TypeScript errors
```

## Next Steps

1. **Add More Charts**: Integrate Plotly.js for advanced visualizations
2. **Real-time Updates**: Add WebSocket for live metrics
3. **Authentication**: Add user authentication if needed
4. **Export Features**: Add PDF/Excel export
5. **Dark Mode**: Add theme toggle

## Showcase Tips

- **Demo Flow**: Home → Predictor → Performance → Monitoring
- **Highlight**: Real-time predictions and smooth animations
- **Mention**: Modern tech stack (Next.js, TypeScript, Tailwind)
- **Emphasize**: Production-ready code and deployment

---

**Ready to impress! 🚀**



