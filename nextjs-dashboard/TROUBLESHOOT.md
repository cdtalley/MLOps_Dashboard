# 🚨 Troubleshooting Guide

## What Error Are You Seeing?

### 1. Browser Shows "Cannot GET /"
→ Server isn't running. Start it:
```bash
npm run dev
```

### 2. White Screen / Nothing Loads
→ Check browser console (F12) for errors
→ Check terminal for compilation errors

### 3. "Module not found" Errors
→ Run:
```bash
rm -rf node_modules .next
npm install
npm run dev
```

### 4. Port 3000 Already in Use
→ Use different port:
```bash
npm run dev -- -p 3001
```
Then visit: http://localhost:3001

### 5. TypeScript Errors
→ May need to rebuild:
```bash
npm run build
```

## Quick Test

Try this simple test:
```bash
cd nextjs-dashboard
node --version  # Should be 18+
npm --version   # Should be 9+
npm run dev
```

## Still Not Working?

Tell me the exact error message you see and I'll fix it!

Common issues:
- Missing dependencies
- Port conflicts  
- TypeScript errors
- Import path issues

