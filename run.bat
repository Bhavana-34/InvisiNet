@echo off
echo ╔═══════════════════════════════════════════════════════╗
echo ║                                                       ║
echo ║           🪄  THE INVISIBLE CLOAK  🪄                 ║
echo ║                                                       ║
echo ║     "Inspired by Harry Potter's Invisibility Cloak"  ║
echo ║                                                       ║
echo ╚═══════════════════════════════════════════════════════╝
echo.
echo 🔍 Checking Python installation...
python --version
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.8+ first.
    pause
    exit /b 1
)
echo ✅ Python found!
echo.

echo 🔍 Checking if virtual environment exists...
if not exist "venv\" (
    echo 📦 Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created!
) else (
    echo ✅ Virtual environment found!
)
echo.

echo 🔌 Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)
echo ✅ Virtual environment activated!
echo.

echo 🔍 Checking if dependencies are installed...
python -c "import cv2" 2>nul
if errorlevel 1 (
    echo 📦 Installing dependencies... (This may take a few minutes)
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install dependencies
        pause
        exit /b 1
    )
    echo ✅ Dependencies installed!
) else (
    echo ✅ Dependencies already installed!
)
echo.

echo 🚀 Starting Invisible Cloak application...
echo.
echo ⚡ IMPORTANT: When prompted, STEP OUT OF THE FRAME for background capture!
echo.
timeout /t 3 /nobreak >nul

python main.py

if errorlevel 1 (
    echo.
    echo ❌ Application exited with error
    pause
)

deactivate
