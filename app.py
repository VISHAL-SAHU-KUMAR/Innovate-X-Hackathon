from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os
from config import Config

app = Flask(__name__)

# Load models
try:
    climate_model = joblib.load(Config.CLIMATE_MODEL_PATH)
    anomaly_model = joblib.load(Config.ANOMALY_MODEL_PATH)
    infra_model = joblib.load(Config.INFRA_MODEL_PATH)
except FileNotFoundError:
    print("Models not found. Please run the training scripts first.")
    print(f"Looking for models in: {Config.MODEL_PATH}")
    climate_model = None
    anomaly_model = None
    infra_model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get climate data from form
        temp = float(request.form['temperature'])
        rain = float(request.form['rainfall'])
        humidity = float(request.form['humidity'])

        features = np.array([[temp, rain, humidity]])

        # Make predictions
        climate_pred = climate_model.predict(features)[0] if climate_model else 0
        anomaly_pred = anomaly_model.predict(features)[0] if anomaly_model else 1
        
        # Get infrastructure data from form
        vibration = float(request.form['vibration'])
        load = float(request.form['load'])
        age = float(request.form['age'])

        infra_features = np.array([[vibration, load, age]])
        infra_pred = infra_model.predict(infra_features)[0] if infra_model else 0

        return render_template('dashboard.html',
                               climate=climate_pred,
                               anomaly=anomaly_pred,
                               infra=infra_pred)
    except Exception as e:
        return f"Error processing prediction: {str(e)}"

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for getting predictions in JSON format"""
    try:
        data = request.get_json()
        
        # Climate predictions
        temp = float(data['temperature'])
        rain = float(data['rainfall'])
        humidity = float(data['humidity'])
        features = np.array([[temp, rain, humidity]])

        climate_pred = climate_model.predict(features)[0] if climate_model else 0
        anomaly_pred = anomaly_model.predict(features)[0] if anomaly_model else 1

        # Infrastructure predictions
        vibration = float(data['vibration'])
        load = float(data['load'])
        age = float(data['age'])
        infra_features = np.array([[vibration, load, age]])
        infra_pred = infra_model.predict(infra_features)[0] if infra_model else 0

        return jsonify({
            'climate_risk': int(climate_pred),
            'anomaly_detected': int(anomaly_pred),
            'infrastructure_risk': int(infra_pred)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)