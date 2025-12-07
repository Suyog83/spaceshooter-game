# Deploy Space Shooter Game to GitHub - Quick Guide

## Prerequisites
- GitHub account (free at https://github.com)
- Git installed (https://git-scm.com/download/win for Windows)

## Step-by-Step Guide

### Step 1: Create GitHub Account (if you don't have one)
1. Go to https://github.com
2. Click "Sign up"
3. Fill in your details
4. Verify your email
5. Done!

### Step 2: Create a New Repository on GitHub
1. Click the **+** icon (top right) → "New repository"
2. Repository name: `spaceshooter-game`
3. Description: `A fun space shooter game built with Python and Pygame`
4. Choose **Public** (so others can see it)
5. **Important**: Do NOT check "Initialize this repository with a README"
6. Click **"Create repository"**

### Step 3: Copy Your Repository URL
After creating, you'll see a page with your repository URL. It should look like:
```
https://github.com/YOUR-USERNAME/spaceshooter-game.git
```
**Copy this URL** (you'll need it in the next step)

### Step 4: Install Git (if not installed)
1. Go to https://git-scm.com/download/win
2. Download and run the installer
3. Use default settings
4. Restart your computer (optional but recommended)

### Step 5: Deploy Using the Script
1. In your game folder, double-click: **`deploy_to_github.bat`**
2. The script will guide you through the process
3. When asked for your repository URL, paste the URL you copied in Step 3
4. Enter your Git name and email when prompted
5. Let it finish!

### Step 6: Verify It Worked
1. Go back to GitHub in your browser
2. Refresh the page (or navigate to your repository)
3. You should see all your game files!

---

## Manual Method (If Script Doesn't Work)

Open Command Prompt in your game folder and run these commands:

```bash
git init
git add .
git commit -m "Initial commit - Space Shooter Game"
git remote add origin https://github.com/YOUR-USERNAME/spaceshooter-game.git
git branch -M main
git push -u origin main
```

When pushing, you'll be asked to authenticate:
- Use your GitHub username and password, OR
- Use a Personal Access Token (recommended)

---

## How to Share Your Game

Once deployed, you can share the link:
```
https://github.com/YOUR-USERNAME/spaceshooter-game
```

People can download and play by:
```bash
git clone https://github.com/YOUR-USERNAME/spaceshooter-game
cd spaceshooter-game
pip install -r requirements.txt
python main.py
```

Or they can:
1. Click "Code" → "Download ZIP"
2. Extract and run `RUN_GAME.bat`

---

## Updating Your Game (After Initial Deploy)

After making changes, run these commands:

```bash
git add .
git commit -m "Description of what you changed"
git push
```

---

## Troubleshooting

### "Git is not recognized"
- Git is not installed. Download from https://git-scm.com/download/win
- After installing, restart Command Prompt

### "Authentication failed"
- Check your username and password
- Or create a Personal Access Token:
  1. Go to GitHub Settings → Developer settings → Personal access tokens
  2. Create new token with "repo" scope
  3. Use token instead of password

### "Could not resolve host"
- Check your internet connection
- Make sure your firewall isn't blocking Git

### Already have a local git repository?
The script will handle it automatically.

---

## What Gets Uploaded?

✅ **Will be uploaded:**
- All Python files (.py)
- assets/ folder (images and sounds)
- requirements.txt
- All markdown files
- Launcher scripts (.bat, .sh)

❌ **Won't be uploaded:**
- __pycache__ folder
- .pyc files
- Virtual environments
- .git folder

---

## Next Steps

1. ✅ Deploy to GitHub
2. 📤 Share the repository link with friends
3. 💬 Ask for feedback and bug reports
4. 🔄 Update your game and push changes

Enjoy sharing your game! 🎮
