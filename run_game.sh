#!/bin/bash

echo "========================================"
echo "  SPACE SHOOTER GAME - Quick Launcher"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python from: https://www.python.org/downloads/"
    exit 1
fi

echo "Python found! Installing dependencies..."
echo ""

# Install/upgrade pygame
pip3 install --upgrade pygame

echo ""
echo "========================================"
echo "  Starting Space Shooter Game..."
echo "========================================"
echo ""

# Run the game
python3 main.py
