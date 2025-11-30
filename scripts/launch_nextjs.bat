@echo off
REM Launch script for Next.js dashboard (Windows)

echo 🚀 Launching MLOps Showcase Dashboard (Next.js)...
echo 📊 Dashboard will open at http://localhost:3000
echo.

cd nextjs-dashboard

REM Check if node_modules exists
if not exist "node_modules" (
    echo 📦 Installing dependencies...
    call npm install
)

echo 🔥 Starting development server...
call npm run dev



