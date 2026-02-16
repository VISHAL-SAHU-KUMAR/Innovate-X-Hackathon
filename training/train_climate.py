import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os
import sys

# Add the parent directory to the path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

# Create models directory if it doesn't exist
os.makedirs(Config.MODEL_PATH, exist_ok=True)

# Sample data for demonstration
sample_data = {
    'temperature': [32, 28, 35, 25, 30, 33, 27, 29, 31, 26, 34, 24],
    'rainfall': [120, 20, 150, 10, 80, 110, 25, 60, 90, 15, 130, 5],
    'humidity': [80, 50, 85, 40, 70, 82, 45, 65, 75, 35, 88, 30],
    'flood_risk': [1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0]
}

df = pd.DataFrame(sample_data)

X = df[['temperature','rainfall','humidity']]
y = df['flood_risk']

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, Config.CLIMATE_MODEL_PATH)
print("Climate model saved")