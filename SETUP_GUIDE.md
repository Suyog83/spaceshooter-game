# Space Shooter Game - Setup & Play Guide

Welcome! This guide will help you get the Space Shooter game running on your computer.

## System Requirements
- **Python**: 3.7 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: 512 MB minimum
- **Disk Space**: 500 MB

## Installation Instructions

### Step 1: Install Python
1. Download Python from https://www.python.org/downloads/
2. **Important**: During installation, check the box "Add Python to PATH"
3. Verify installation by opening Command Prompt/Terminal and typing:
   ```
   python --version
   ```

### Step 2: Download the Game
- Download all game files from the shared repository or folder
- Extract to a folder on your computer (e.g., `C:\Games\ShootingGame`)

### Step 3: Install Dependencies
1. Open Command Prompt (Windows) or Terminal (macOS/Linux)
2. Navigate to the game folder:
   ```
   cd path\to\ShootingGame
   ```
3. Install required packages:
   ```
   pip install -r requirements.txt
   ```

### Step 4: Play the Game!
Run the game with:
```
python main.py
```

## Controls
- **Arrow Keys**: Move left/right
- **SPACE**: Shoot
- **UP/DOWN**: Select ship at startup
- **ENTER**: Confirm ship selection
- **P**: Play again (after game over)
- **Q**: Quit game

## Game Features
- 🚀 Multiple ship types with unique abilities
- ⭐ Animated parallax space background
- 👽 Various enemy types
- 🎁 Power-ups (shields, rapid fire, etc.)
- 🤖 Boss battles
- 📊 High score tracking
- 🔊 Sound effects and background music

## Troubleshooting

### "pygame not found" error
```
pip install pygame
```

### Game runs slowly
- Close other programs to free up RAM
- Reduce screen resolution if available

### No sound
- Ensure sound files exist in `assets/sounds/` folder
- Check system volume

### Game won't start
1. Verify Python is in PATH
2. Check all files are in the correct folder
3. Try: `pip install --upgrade pygame`

## File Structure
```
ShootingGame/
├── main.py              # Main game file
├── player.py            # Player ship class
├── enemy.py             # Enemy class
├── bullet.py            # Bullet class
├── boss.py              # Boss class
├── powerup.py           # Power-up class
├── requirements.txt     # Python dependencies
├── assets/              # Game images and sounds
│   ├── images/
│   └── sounds/
└── high_score.txt       # Saves your high score
```

## Tips for Better Performance
- Close unnecessary background applications
- Use a wired network if playing online
- Update your graphics drivers

## Contact & Support
For issues or questions, check the project documentation or contact the developer.

Enjoy the game! 🎮
