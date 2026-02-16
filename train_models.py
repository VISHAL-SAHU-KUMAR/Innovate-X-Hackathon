"""
Training script to train all models at once
"""

import subprocess
import sys
import os

def train_models():
    print("Starting model training...")
    
    # Training scripts to run
    training_scripts = [
        'training/train_climate.py',
        'training/train_anomaly.py',
        'training/train_infra.py'
    ]
    
    for script in training_scripts:
        print(f"Running {script}...")
        try:
            result = subprocess.run([sys.executable, script], 
                                  cwd=os.path.dirname(os.path.abspath(__file__)), 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✓ Successfully trained with {script}")
                print(result.stdout)
            else:
                print(f"✗ Error training with {script}:")
                print(result.stderr)
        except Exception as e:
            print(f"✗ Failed to run {script}: {str(e)}")
    
    print("\nModel training completed!")

if __name__ == "__main__":
    train_models()