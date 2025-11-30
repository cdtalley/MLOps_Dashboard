# 🔧 Quick Fix - Server Not Starting

## Try This First:

### Option 1: Use the Startup Script
```powershell
.\start-server.ps1
```

Or double-click: `start-server.bat`

### Option 2: Manual Start
```bash
# 1. Clean everything
rm -rf .next node_modules

# 2. Reinstall
npm install

# 3. Start
npm run dev
```

### Option 3: Try Different Port
```bash
npm run dev -- -p 3001
```
Then visit: http://localhost:3001

## Common Issues:

### Port 3000 Already in Use
```bash
# Find what's using it
netstat -ano | findstr :3000

# Kill it or use different port
npm run dev -- -p 3001
```

### Build Errors
```bash
# Clean build
rm -rf .next
npm run build
npm run dev
```

### Module Errors
```bash
rm -rf node_modules package-lock.json
npm install
```

## Still Not Working?

Check the terminal output for specific error messages and share them!

