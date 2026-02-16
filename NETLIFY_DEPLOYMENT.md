# Netlify Deployment Guide

## 🌐 Deploy UrbanShield AI on Netlify

**Important Note**: Netlify primarily hosts static websites, but UrbanShield AI is a Flask (Python) application with dynamic features. For a Python Flask application like UrbanShield AI, you should use platforms like:

- **Render.com** (recommended)
- **Railway.app**
- **Heroku** (legacy)
- **PythonAnywhere**
- **AWS Elastic Beanstalk**

However, if you want to deploy the frontend part of your application (HTML/CSS/JS) to Netlify, here's how:

## ⚠️ Important: Flask Apps Need Server-Side Hosting

Since UrbanShield AI uses Flask (Python backend) with machine learning models, it **cannot run directly on Netlify**. Netlify only serves static files (HTML, CSS, JS).

## 🔧 Recommended Solution: Deploy to Render.com

### 1. Deploy UrbanShield AI to Render.com

#### A. Prepare your repository on GitHub
- Push your entire UrbanShield AI project to GitHub
- Make sure your `render.yaml` file exists (we created this already)

#### B. Deploy to Render
1. Go to [https://render.com](https://render.com)
2. Sign up/login with your GitHub account
3. Click "New +" → "Web Service"
4. Connect to your GitHub repository (Innovate-X-Hackathon)
5. Select the repository you pushed
6. Environment: "Python"
7. Branch: "main"
8. Build Command: `pip install -r requirements.txt`
9. Start Command: `python app.py`
10. Name your service (e.g., "urbanshield-ai")
11. Click "Create Web Service"

### 2. Alternative: Railway.app Deployment

1. Go to [https://railway.app](https://railway.app)
2. Sign in with GitHub
3. Click "New Project"
4. Select your repository
5. Railway will automatically detect it's a Python project
6. Go to Settings → Environment Variables (if needed)
7. Deploy!

## 🏗️ If You Want to Create a Static Preview for Netlify

If you want to showcase the frontend components on Netlify:

1. Create a static version of your frontend:
   - Copy the HTML templates from `templates/`
   - Convert them to static HTML files
   - Include the CSS and JS from `static/`
   - Add mock data to simulate the API responses

2. Then deploy the static folder to Netlify:
   - Go to [https://netlify.com](https://netlify.com)
   - Drag and drop your static folder
   - Or connect to a GitHub repo containing static files

## 📋 Deployment Checklist

- [ ] Push all code to GitHub
- [ ] Verify `requirements.txt` exists
- [ ] Verify `app.py` exists and works locally
- [ ] Verify `render.yaml` exists for Render deployment
- [ ] Test local version: `python app.py`
- [ ] Deploy to Render.com (recommended) or Railway.app

## 🚀 Recommended: Render.com Deployment

This is the best option for your UrbanShield AI Flask application:

1. Your `render.yaml` file is already created in the project root
2. Push your code to GitHub
3. Connect Render to your GitHub repo
4. Render will automatically use the configuration in `render.yaml`

Your application will be deployed with the proper Python runtime and dependencies!