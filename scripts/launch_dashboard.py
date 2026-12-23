"""Launch script for the Streamlit dashboard."""
import subprocess
import sys
from pathlib import Path

def main():
    """Launch the Streamlit dashboard."""
    app_path = Path(__file__).parent.parent / "streamlit_app.py"
    
    if not app_path.exists():
        print(f"Error: Dashboard not found at {app_path}")
        print("Streamlit is not in this repo. Use the Next.js app:")
        print("  cd nextjs-dashboard && npm install && npm run dev")
        sys.exit(1)
    
    print("🚀 Launching MLOps Showcase Dashboard...")
    print("📊 Dashboard will open in your default browser")
    print("🔗 URL: http://localhost:8501")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", str(app_path),
            "--server.port", "8501",
            "--server.headless", "true",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n\n👋 Dashboard stopped. Goodbye!")

if __name__ == "__main__":
    main()



