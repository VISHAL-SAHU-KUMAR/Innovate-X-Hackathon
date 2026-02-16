import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'urban-shield-ai-secret-key'
    MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models')
    DATA_PATH = os.path.join(os.path.dirname(__file__), 'data')
    STATIC_PATH = os.path.join(os.path.dirname(__file__), 'static')
    TEMPLATES_PATH = os.path.join(os.path.dirname(__file__), 'templates')
    
    # Model file paths
    CLIMATE_MODEL_PATH = os.path.join(MODEL_PATH, 'climate_model.pkl')
    ANOMALY_MODEL_PATH = os.path.join(MODEL_PATH, 'anomaly_model.pkl')
    INFRA_MODEL_PATH = os.path.join(MODEL_PATH, 'infra_model.pkl')