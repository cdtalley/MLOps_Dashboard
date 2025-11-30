@echo off
echo 🚀 Starting MLOps Dashboard Server...
echo.

REM Kill existing Node processes
echo Cleaning up existing processes...
taskkill /F /IM node.exe 2>nul
timeout /t 2 /nobreak >nul

REM Check if node_modules exists
if not exist "node_modules" (
    echo 📦 Installing dependencies...
    call npm install
)

REM Check if .next exists
if not exist ".next" (
    echo 🔨 Building project...
    call npm run build
)

echo.
echo ✅ Starting development server...
echo.
echo 🌐 Dashboard will be available at: http://localhost:3000
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the server
call npm run dev

