# 🧪 Test Server Status

## Check if Server is Running:

```powershell
# Check port 3000
netstat -ano | findstr ":3000"

# Check Node processes
Get-Process -Name node
```

## If Server Won't Start:

### Step 1: Check for Errors
Look at the terminal output - what error do you see?

### Step 2: Try Clean Start
```powershell
# Stop all Node processes
Get-Process -Name node | Stop-Process -Force

# Remove build cache
Remove-Item -Recurse -Force .next -ErrorAction SilentlyContinue

# Start fresh
npm run dev
```

### Step 3: Check Port
```powershell
# See what's on port 3000
netstat -ano | findstr ":3000"

# If something else is using it, use different port
$env:PORT=3001
npm run dev
```

### Step 4: Verify Installation
```powershell
# Check Node version (need 18+)
node --version

# Reinstall if needed
Remove-Item -Recurse -Force node_modules
npm install
```

## Common Error Messages:

**"Port 3000 is already in use"**
→ Use: `npm run dev -- -p 3001`

**"Cannot find module"**
→ Run: `npm install`

**"Failed to compile"**
→ Check TypeScript errors in terminal

**"EADDRINUSE"**
→ Port is busy, use different port

---

**Share the exact error message you see and I'll fix it!**

