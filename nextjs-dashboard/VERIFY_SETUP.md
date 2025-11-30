# ✅ Verify Your Setup

## Quick Check:

Run these commands one by one:

```powershell
# 1. Check you're in the right folder
pwd
# Should show: ...\MLOps\nextjs-dashboard

# 2. Check Node.js
node --version
# Should show: v18+ or v20+

# 3. Check dependencies
Test-Path node_modules
# Should show: True

# 4. Try building
npm run build
# Should complete successfully

# 5. Start server (in foreground so you see output)
npm run dev
```

## What You Should See:

When `npm run dev` runs successfully, you'll see:

```
▲ Next.js 14.2.33
- Local:        http://localhost:3000
✓ Ready in 2.5s
```

## If It Doesn't Work:

**Share the EXACT error message** from the terminal and I'll fix it!

Common issues:
- Port conflict → Use `npm run dev:3001`
- Missing modules → Run `npm install`
- TypeScript errors → Check terminal output

---

**Run `npm run dev` in a visible terminal window so you can see what's happening!**

