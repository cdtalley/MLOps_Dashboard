// Simple Node.js server to test if Next.js works
const { spawn } = require('child_process');
const path = require('path');

console.log('🚀 Starting Next.js development server...');
console.log('📂 Working directory:', __dirname);
console.log('');

const nextDev = spawn('npx', ['next', 'dev', '--port', '3000'], {
  cwd: __dirname,
  stdio: 'inherit',
  shell: true
});

nextDev.on('error', (error) => {
  console.error('❌ Error starting server:', error);
  process.exit(1);
});

nextDev.on('exit', (code) => {
  console.log(`\n⚠️ Server exited with code ${code}`);
  process.exit(code);
});

process.on('SIGINT', () => {
  console.log('\n\n👋 Shutting down server...');
  nextDev.kill();
  process.exit(0);
});

