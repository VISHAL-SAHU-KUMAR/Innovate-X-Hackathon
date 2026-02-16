# GitHub Repository Setup Guide

## 📦 Push UrbanShield AI to GitHub

### 1. Initialize Git Repository
```bash
# Navigate to your project directory
cd UrbanShield-AI

# Initialize git repository
git init

# Add all files to the repository
git add .

# Create first commit
git commit -m "Initial commit: UrbanShield AI - Integrated Smart City Resilience Platform"
```

### 2. Connect to GitHub Repository
```bash
# Add your remote repository (replace with your actual repository URL)
git remote add origin https://github.com/VISHAL-SAHU-KUMAR/Innovate-X-Hackathon.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 3. If you encounter issues with pushing
```bash
# If the repository already exists on GitHub with content
git pull origin main --allow-unrelated-histories
git push origin main
```

### 4. Alternative: Create repository directly from GitHub
1. Go to GitHub.com
2. Create new repository named "Innovate-X-Hackathon"
3. Copy the repository URL
4. Run the git commands above with your repository URL

## 📝 Repository Information
- **Repository Name**: Innovate-X-Hackathon
- **Description**: UrbanShield AI - Integrated Smart City Resilience Platform
- **Tech Stack**: Flask, Scikit-learn, HTML, Bootstrap, Chart.js, Leaflet.js
- **Features**: Climate Risk Prediction, Anomaly Detection, Infrastructure Monitoring