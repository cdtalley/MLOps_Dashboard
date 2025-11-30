# 🔍 Check What's Happening

## Step 1: Is Server Running?

Open a NEW terminal and run:
```bash
cd nextjs-dashboard
npm run dev
```

Look for this message:
```
✓ Ready in X seconds
○ Local: http://localhost:3000
```

## Step 2: Check Browser

1. Open: http://localhost:3000
2. Press F12 to open DevTools
3. Check Console tab for errors
4. Check Network tab - are files loading?

## Step 3: Test Simple Page

Try: http://localhost:3000/test

If that works, Next.js is fine - issue is with main pages.

## Step 4: Common Issues

### "Cannot GET /"
→ Server not running. Start it with `npm run dev`

### White Screen
→ Check browser console (F12) for JavaScript errors

### "Module not found"
→ Run: `npm install` again

### Port Error
→ Try: `npm run dev -- -p 3001`

## Tell Me:

1. What do you see in browser? (white screen? error? nothing?)
2. What's in terminal? (any error messages?)
3. What's in browser console? (F12 → Console tab)

With that info, I can fix it immediately!

