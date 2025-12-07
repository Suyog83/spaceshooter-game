@echo off
echo ========================================
echo   SPACE SHOOTER GAME - Quick Launcher
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo Python found! Installing dependencies...
echo.

REM Install/upgrade pygame
pip install --upgrade pygame

echo.
echo ========================================
echo   Starting Space Shooter Game...
echo ========================================
echo.

REM Run the game
python main.py

pause
