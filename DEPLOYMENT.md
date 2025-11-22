# 🚀 How to Deploy Your LinkedIn Post Generator on Streamlit Cloud

This guide will walk you through deploying your Streamlit app to Streamlit Cloud (free and easy!).

## 📋 Prerequisites

1. **GitHub Account** - You need a GitHub account (free)
2. **Streamlit Cloud Account** - Sign up at [share.streamlit.io](https://share.streamlit.io)
3. **Groq API Key** - You'll need your GROQ_API_KEY

## 🎯 Step-by-Step Deployment

### Step 1: Prepare Your Repository

1. **Initialize Git** (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit - LinkedIn Post Generator"
   ```

2. **Create a GitHub Repository**:
   - Go to [github.com](https://github.com)
   - Click "New repository"
   - Name it (e.g., `linkedin-post-generator`)
   - Don't initialize with README (you already have files)
   - Click "Create repository"

3. **Push to GitHub**:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/linkedin-post-generator.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud

1. **Go to Streamlit Cloud**:
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account

2. **New App**:
   - Click "New app"
   - Select your repository: `YOUR_USERNAME/linkedin-post-generator`
   - Main file path: `main.py`
   - Click "Deploy!"

### Step 3: Add Your API Key (IMPORTANT!)

1. **In Streamlit Cloud Dashboard**:
   - Click on your deployed app
   - Click "⚙️ Settings" (top right)
   - Click "Secrets" in the sidebar

2. **Add Secret**:
   - Click "New secret"
   - Add your Groq API key:
     ```
     GROQ_API_KEY=your_actual_api_key_here
     ```
   - Click "Save"

3. **Redeploy**:
   - The app will automatically redeploy when you save secrets
   - Wait for deployment to complete

### Step 4: Verify Deployment

- Your app should now be live at: `https://YOUR_APP_NAME.streamlit.app`
- Test it by generating a post!

## 📁 Required Files Checklist

Make sure these files are in your repository:

- ✅ `main.py` - Main Streamlit app
- ✅ `post_generater.py` - Post generation logic
- ✅ `fewShots.py` - Few-shot learning class
- ✅ `llm_file.py` - LLM configuration
- ✅ `requirements.txt` - Python dependencies
- ✅ `dataset/preP.json` - Your dataset file
- ✅ `.gitignore` - To exclude sensitive files

## 🔒 Security Notes

- **Never commit `.env` file** - It's in `.gitignore`
- **Use Streamlit Secrets** - For API keys in production
- Your `dataset/` folder will be included in the deployment

## 🐛 Troubleshooting

### App won't start?
- Check that `main.py` is the correct entry point
- Verify all files are committed to GitHub
- Check the deployment logs in Streamlit Cloud

### API Key not working?
- Make sure you added it in Streamlit Secrets (not `.env` file)
- Check the key name matches: `GROQ_API_KEY`
- Redeploy after adding secrets

### Import errors?
- Verify `requirements.txt` has all dependencies
- Check that file names match imports (case-sensitive!)

## 🎉 You're Done!

Your LinkedIn Post Generator is now live and accessible to anyone with the link!

---

**Need Help?** Check [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-community-cloud)

