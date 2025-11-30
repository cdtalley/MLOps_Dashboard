#!/bin/bash
# Launch script for Next.js dashboard

echo "🚀 Launching MLOps Showcase Dashboard (Next.js)..."
echo "📊 Dashboard will open at http://localhost:3000"
echo ""

cd nextjs-dashboard

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm install
fi

echo "🔥 Starting development server..."
npm run dev



