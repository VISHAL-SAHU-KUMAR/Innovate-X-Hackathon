import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os
import sys

# Add the parent directory to the path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

# Sample data for demonstration
sample_data = {
    'vibration': [0.5, 1.2, 0.3, 2.1, 0.8, 1.5, 0.4, 1.8, 0.6, 1.0, 2.5, 0.2],
    'load': [80, 120, 70, 150, 90, 130, 75, 140, 85, 100, 160, 65],
    'age': [5, 15, 3, 20, 8, 18, 4, 16, 6, 10, 25, 2],
    'failure': [0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0]
}

df = pd.DataFrame(sample_data)

X = df[['vibration','load','age']]
y = df['failure']

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, Config.INFRA_MODEL_PATH)
print("Infra model saved")