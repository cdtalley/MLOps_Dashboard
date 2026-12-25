"""Launch script for Voila (notebook as web app)."""
import subprocess
import sys
from pathlib import Path

def main():
    """Launch Voila to convert notebook to web app."""
    notebook_path = Path(__file__).parent.parent / "notebooks" / "end_to_end_mlops_showcase.ipynb"
    
    if not notebook_path.exists():
        print(f"Error: Notebook not found at {notebook_path}")
        print("Showcase notebook is not checked in. See notebooks/README.md.")
        print("For the UI, use: cd nextjs-dashboard && npm install && npm run dev")
        sys.exit(1)
    
    print("🚀 Launching Notebook as Web App (Voila)...")
    print("📓 Converting Jupyter notebook to interactive web application")
    print("🔗 URL: http://localhost:8866")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        subprocess.run([
            sys.executable, "-m", "voila", str(notebook_path),
            "--port=8866",
            "--no-browser"
        ])
    except KeyboardInterrupt:
        print("\n\n👋 Voila stopped. Goodbye!")

if __name__ == "__main__":
    main()



