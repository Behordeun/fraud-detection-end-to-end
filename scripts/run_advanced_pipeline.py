#!/usr/bin/env python3
"""
Advanced pipeline runner with all new features.
"""
import os
import shlex
import subprocess
import sys
from pathlib import Path
import time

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
    print(f"\n🔄 {description}...")
    # Commands are fixed strings in this script, never user input, and run
    # without a shell, so the audit warnings for a variable command are false.
    result = subprocess.run(  # nosec B603  # nosemgrep: python.lang.security.audit.dangerous-subprocess-use-audit.dangerous-subprocess-use-audit
        shlex.split(cmd), capture_output=True, text=True, env=CHILD_ENV
    )
    
    if result.returncode != 0:
        print(f"❌ {description} failed!")
        print(f"Error: {result.stderr}")
        return False
    else:
        print(f"✅ {description} completed!")
        return True

def main():
    """Run the advanced ML pipeline with all features."""
    
    print("🚀 Starting Advanced Fraud Detection Pipeline...")
    
    # Phase 1: Basic Pipeline
    basic_steps = [
        ("python scripts/setup_data.py", "Data Setup"),
        ("python -m fraud_detection.data.preprocessing", "Data Preprocessing"),
        ("python -m fraud_detection.data.feature_engineering", "Feature Engineering")
    ]
    
    for cmd, desc in basic_steps:
        if not run_command(cmd, desc):
            sys.exit(1)
    
    # Phase 2: Advanced Model Training
    print("\n🧠 Phase 2: Advanced Model Training")
    
    advanced_steps = [
        ("python -m fraud_detection.models.model_comparison", "Model Comparison"),
        ("python -m fraud_detection.models.hyperparameter_tuning", "Hyperparameter Tuning"),
        ("python -m fraud_detection.models.train", "Final Model Training"),
        ("python -m fraud_detection.models.evaluate", "Model Evaluation"),
        ("python -m fraud_detection.models.predict", "Prediction Generation")
    ]
    
    for cmd, desc in advanced_steps:
        if not run_command(cmd, desc):
            print(f"⚠️ {desc} failed, continuing with pipeline...")
    
    # Phase 3: Advanced Monitoring
    print("\n📊 Phase 3: Advanced Monitoring")
    
    monitoring_steps = [
        ("python -m fraud_detection.monitoring.advanced_drift_detection", "Drift Detection"),
        ("python -m fraud_detection.monitoring.simulate_data_drift", "Drift Simulation"),
        ("python -m fraud_detection.monitoring.data_drift", "Data Drift Analysis"),
        ("python -m fraud_detection.monitoring.model_drift", "Model Drift Analysis")
    ]
    
    for cmd, desc in monitoring_steps:
        if not run_command(cmd, desc):
            print(f"⚠️ {desc} failed, continuing...")
    
    print("\n" + "="*70)
    print("🎉 ADVANCED PIPELINE COMPLETED!")
    print("="*70)
    
    print("\n🌟 New Advanced Features Available:")
    print("1. 🔧 Hyperparameter Tuning: Automated optimization with Optuna")
    print("2. 🏆 Model Comparison: RandomForest vs GBT vs LogisticRegression")
    print("3. 🌊 Real-time Streaming: Kafka producer/consumer")
    print("4. 📈 Advanced Drift Detection: PSI, KS tests, JS distance")
    print("5. 🔄 CI/CD Pipeline: GitHub Actions automation")
    
    print("\n🚀 Quick Start Commands:")
    print("# Start Kafka infrastructure")
    print("docker-compose -f docker-compose-kafka.yml up -d")
    print("\n# Start real-time streaming")
    print("python -m fraud_detection.streaming.kafka_producer &")
    print("python -m fraud_detection.streaming.kafka_consumer &")
    print("\n# Start monitoring dashboard")
    print("streamlit run src/fraud_detection/monitoring/dashboard.py")
    print("\n# Start MLflow and API")
    print("mlflow ui --host 0.0.0.0 --port 5000 &")
    print("python -m uvicorn fraud_detection.api.app:app --host 0.0.0.0 --port 8000 &")
    
    print("\n📊 Access Points:")
    print("- MLflow UI: http://localhost:5000")
    print("- API Docs: http://localhost:8000/docs")
    print("- Kafka UI: http://localhost:8090")
    print("- Monitoring Dashboard: http://localhost:8501")

if __name__ == "__main__":
    main()