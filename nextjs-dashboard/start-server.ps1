# PowerShell script to start Next.js server reliably

Write-Host "🚀 Starting MLOps Dashboard Server..." -ForegroundColor Cyan

# Kill any existing Node processes on port 3000
Write-Host "`nCleaning up existing processes..." -ForegroundColor Yellow
Get-Process -Name node -ErrorAction SilentlyContinue | Stop-Process -Force
Start-Sleep -Seconds 2

# Check if node_modules exists
if (-not (Test-Path "node_modules")) {
    Write-Host "`n📦 Installing dependencies..." -ForegroundColor Yellow
    npm install
}

# Check if .next exists, if not build first
if (-not (Test-Path ".next")) {
    Write-Host "`n🔨 Building project..." -ForegroundColor Yellow
    npm run build
}

Write-Host "`n✅ Starting development server..." -ForegroundColor Green
Write-Host "`n🌐 Dashboard will be available at: http://localhost:3000" -ForegroundColor Cyan
Write-Host "`nPress Ctrl+C to stop the server`n" -ForegroundColor Yellow

# Start the server
npm run dev

