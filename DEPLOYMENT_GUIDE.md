# UrbanShield AI - Deployment Guide

## 🚀 Deployment Options

### 1. Render.com (Recommended)
Best option for Python Flask applications with ML models.

#### Setup:
1. Push your code to GitHub:
   ```bash
   cd UrbanShield-AI
   git init
   git add .
   git commit -m "Initial commit: UrbanShield AI"
   git remote add origin https://github.com/VISHAL-SAHU-KUMAR/Innovate-X-Hackathon.git
   git branch -M main
   git push -u origin main
   ```

2. Deploy to Render:
   - Go to [https://render.com](https://render.com)
   - Connect your GitHub account
   - Create new "Web Service"
   - Select your repository
   - Use these settings:
     - Environment: Python
     - Build Command: `pip install -r requirements.txt`
     - Start Command: `python app.py`
   - Your app will be deployed with automatic SSL

### 2. Railway.app (Alternative)
Another great option for Python applications.

#### Setup:
1. Go to [https://railway.app](https://railway.app)
2. Connect to GitHub
3. Import your repository
4. Railway will automatically detect Python/Flask
5. Deploy with one click

### 3. Heroku (Legacy but still works)
#### Setup:
1. Install Heroku CLI
2. Login: `heroku login`
3. Create app: `heroku create your-app-name`
4. Set buildpack: `heroku buildpacks:set heroku/python`
5. Deploy: `git push heroku main`

## 📋 Prerequisites for Deployment

### A. Verify your project structure:
```
UrbanShield-AI/
├── app.py                 # Main Flask application
├── requirements.txt       # Dependencies
├── render.yaml           # Render deployment config
├── Procfile              # Heroku deployment (optional)
├── models/               # Trained ML models
│   ├── climate_model.pkl
│   ├── anomaly_model.pkl
│   └── infra_model.pkl
├── training/             # Training scripts
├── templates/            # HTML templates
├── static/               # CSS, JS, images
└── data/                 # Sample datasets
```

### B. Verify your requirements.txt:
```
flask>=2.3.3
pandas>=2.0.3
scikit-learn>=1.3.0
joblib>=1.3.2
matplotlib>=3.7.2
numpy>=1.24.3
```

### C. Verify your render.yaml (already created):
```yaml
services:
  - type: web
    name: urbanshield-ai
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python app.py
    envVars:
      - key: PYTHON_VERSION
        value: 3.9.16
    healthCheckPath: /
```

## 🏗️ Creating a Procfile for Heroku (optional):
```
web: python app.py
```

## 🧪 Testing Before Deployment

Test your application locally:
```bash
# Make sure models are trained
python train_models.py

# Run the application
python app.py

# Visit http://127.0.0.1:5000
```

## 🚢 Deployment Steps

### Step 1: Prepare GitHub Repository
```bash
cd UrbanShield-AI

# Initialize git if not already done
git init

# Add all files
git add .

# Commit changes
git commit -m "Complete UrbanShield AI project with ML models and dashboard"

# Connect to your GitHub repository
git remote add origin https://github.com/VISHAL-SAHU-KUMAR/Innovate-X-Hackathon.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 2: Deploy to Render.com (Recommended)

1. Go to [https://render.com](https://render.com)
2. Sign in with GitHub
3. Click "New +" → "Web Service"
4. Select your repository
5. Configure:
   - Environment: Python
   - Branch: main
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
6. Click "Create Web Service"

### Step 3: Verify Deployment
- Once deployed, Render will provide a URL like `https://your-app.onrender.com`
- Visit the URL to confirm your UrbanShield AI application is running
- Test all features: form submission, predictions, dashboard, map

## ⚠️ Important Notes

1. **ML Model Compatibility**: Since we're using scikit-learn models, ensure the scikit-learn version on the deployment server is compatible with the version used for training.

2. **Static Assets**: Your HTML templates, CSS, and JS files will be served correctly.

3. **Environment Variables**: If needed, add environment variables through the deployment platform's dashboard.

4. **Database**: Currently using in-memory processing. For production, consider adding a proper database.

## 🎯 Success Criteria

Your UrbanShield AI application is successfully deployed when:
- [ ] Site loads at the deployment URL
- [ ] Homepage displays correctly with form
- [ ] Form accepts input and returns predictions
- [ ] Dashboard shows risk metrics
- [ ] Map visualization works
- [ ] Charts display properly
- [ ] All ML models return predictions

## 🔗 Useful Links
- Render.com: https://render.com
- Railway.app: https://railway.app
- GitHub: https://github.com

Good luck with your deployment! 🚀