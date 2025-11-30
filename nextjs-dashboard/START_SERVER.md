# 🚀 How to Start the Server

## Method 1: Simple Command (Recommended)

Open PowerShell in `nextjs-dashboard` folder and run:

```powershell
npm run dev
```

Wait for: `✓ Ready in X seconds`  
Then open: **http://localhost:3000**

## Method 2: Using Startup Script

Double-click: `start-server.bat`  
Or run: `.\start-server.ps1`

## Method 3: Node Server Script

```powershell
npm run start:server
```

## Method 4: Manual

```powershell
npx next dev --port 3000
```

## If Port 3000 is Busy:

```powershell
npm run dev:3001
# Then visit: http://localhost:3001
```

## What to Look For:

✅ **Success message:**
```
✓ Ready in 2.5s
○ Local: http://localhost:3000
```

❌ **If you see errors:**
- Share the error message
- Check if port 3000 is free
- Try port 3001 instead

## Troubleshooting:

1. **"Port already in use"**
   → Use: `npm run dev:3001`

2. **"Cannot find module"**
   → Run: `npm install`

3. **"Failed to compile"**
   → Check terminal for TypeScript errors

4. **Nothing happens**
   → Wait 10-15 seconds for first compile
   → Check terminal output

---

**The server takes 10-30 seconds to compile on first run. Be patient!**

