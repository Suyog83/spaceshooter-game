@echo off
REM GitHub Deployment Script for Space Shooter Game
REM This script will help you deploy your game to GitHub

echo ========================================
echo   SPACE SHOOTER - GitHub Deployment
echo ========================================
echo.

REM Check if Git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo.
    echo Please install Git from: https://git-scm.com/download/win
    echo Then run this script again.
    echo.
    pause
    exit /b 1
)

echo Git found!
echo.
echo ========================================
echo   SETUP INSTRUCTIONS
echo ========================================
echo.
echo 1. Go to https://github.com and sign up (if you don't have an account)
echo 2. Create a NEW EMPTY repository named: spaceshooter-game
echo 3. Do NOT initialize with README
echo 4. Copy the repository URL (should look like:)
echo    https://github.com/YOUR-USERNAME/spaceshooter-game.git
echo.
echo ========================================
echo.
set /p REPO_URL="Enter your GitHub repository URL: "

if "%REPO_URL%"=="" (
    echo ERROR: No URL provided!
    pause
    exit /b 1
)

echo.
echo Setting up Git repository...
echo.

REM Initialize git if not already initialized
if not exist .git (
    echo Initializing git repository...
    git init
    echo.
)

REM Configure git user (optional but recommended)
echo.
set /p GIT_NAME="Enter your name (for commits): "
set /p GIT_EMAIL="Enter your email (for commits): "

if not "%GIT_NAME%"=="" (
    git config user.name "%GIT_NAME%"
)
if not "%GIT_EMAIL%"=="" (
    git config user.email "%GIT_EMAIL%"
)

REM Add all files
echo.
echo Adding all files...
git add .

REM Create initial commit
echo.
echo Creating initial commit...
git commit -m "Initial commit - Space Shooter Game"

REM Add remote
echo.
echo Adding GitHub remote...
git remote remove origin 2>nul
git remote add origin %REPO_URL%

REM Push to GitHub
echo.
echo Pushing to GitHub...
echo Note: You may be asked to log in with your GitHub credentials
echo.
git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo ERROR: Push failed!
    echo Please check your URL and try again.
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   SUCCESS!
echo ========================================
echo.
echo Your game has been deployed to GitHub!
echo.
echo Repository URL: %REPO_URL%
echo.
echo You can now share this link with others to play your game!
echo.
pause
