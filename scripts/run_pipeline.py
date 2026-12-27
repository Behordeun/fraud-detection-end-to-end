#!/usr/bin/env python3
"""
Complete pipeline runner script.
"""
import os
import shlex
import subprocess
import sys
from pathlib import Path

# The steps run as `python -m fraud_detection...`, so make the checkout's src
# importable even when the package is not pip-installed.
SRC_DIR = Path(__file__).resolve().parent.parent / "src"
CHILD_ENV = {
    **os.environ,
    "PYTHONPATH": os.pathsep.join(
        filter(None, [str(SRC_DIR), os.environ.get("PYTHONPATH")])
    ),
}


def run_command(cmd, description):
    """Run a command and handle errors."""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"Command: {cmd}")
    print(f"{'='*50}")
    
    # Commands are fixed strings in this script, never user input, and run
    # without a shell, so the audit warnings for a variable command are false.
    result = subprocess.run(  # nosec B603  # nosemgrep: python.lang.security.audit.dangerous-subprocess-use-audit.dangerous-subprocess-use-audit
        shlex.split(cmd), capture_output=True, text=True, env=CHILD_ENV
    )
    
    if result.returncode != 0:
        print(f"ERROR: {description} failed!")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")
        return False
    else:
        print(f"SUCCESS: {description} completed!")
        if result.stdout:
            print(f"Output: {result.stdout}")
        return True

def main():
    """Run the complete ML pipeline."""
    
    print("🚀 Starting Fraud Detection Pipeline...")
    
    # Step 1: Setup data
    if not run_command("python scripts/setup_data.py", "Data Setup"):
        sys.exit(1)
    
    # Step 2: Run individual pipeline steps
    steps = [
        ("python -m fraud_detection.data.preprocessing", "Data Preprocessing"),
        ("python -m fraud_detection.data.feature_engineering", "Feature Engineering"),
        ("python -m fraud_detection.models.train", "Model Training"),
        ("python -m fraud_detection.models.evaluate", "Model Evaluation"),
        ("python -m fraud_detection.models.predict", "Prediction Generation")
    ]
    
    for cmd, desc in steps:
        if not run_command(cmd, desc):
            print(f"❌ Pipeline failed at: {desc}")
            sys.exit(1)
    
    print("\n" + "="*60)
    print("✅ PIPELINE COMPLETED SUCCESSFULLY!")
    print("="*60)
    
    print("\n🌐 Available Services:")
    print("- MLflow UI: http://localhost:5000")
    print("- API Documentation: http://localhost:8000/docs")
    print("- Monitoring Dashboard: streamlit run src/fraud_detection/monitoring/dashboard.py")
    
    print("\n🚀 Quick Start Commands:")
    print("# Start MLflow UI")
    print("mlflow ui --host 0.0.0.0 --port 5000")
    print("\n# Start API server")
    print("python -m uvicorn fraud_detection.api.app:app --host 0.0.0.0 --port 8000")
    print("\n# Start monitoring dashboard")
    print("streamlit run src/fraud_detection/monitoring/dashboard.py")
    print("\n# Start all infrastructure")
    print("docker-compose up -d")

if __name__ == "__main__":
    main()