"""Launch script for the Dash dashboard."""
import subprocess
import sys
from pathlib import Path

def main():
    """Launch the Dash dashboard."""
    app_path = Path(__file__).parent.parent / "dash_app.py"
    
    if not app_path.exists():
        print(f"Error: Dashboard not found at {app_path}")
        print("Plotly Dash is not in this repo. Use the Next.js app:")
        print("  cd nextjs-dashboard && npm install && npm run dev")
        sys.exit(1)
    
    print("🚀 Launching MLOps Showcase Dashboard (Plotly Dash)...")
    print("📊 Dashboard will open in your default browser")
    print("🔗 URL: http://localhost:8050")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        subprocess.run([
            sys.executable, str(app_path)
        ])
    except KeyboardInterrupt:
        print("\n\n👋 Dashboard stopped. Goodbye!")

if __name__ == "__main__":
    main()



