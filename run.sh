#!/bin/bash

cat << "EOF"
╔═══════════════════════════════════════════════════════╗
║                                                       ║
║           🪄  THE INVISIBLE CLOAK  🪄                 ║
║                                                       ║
║     "Inspired by Harry Potter's Invisibility Cloak"  ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝
EOF

echo ""
echo "🔍 Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python not found! Please install Python 3.8+ first."
    exit 1
fi
echo "✅ Python found: $(python3 --version)"
echo ""

echo "🔍 Checking if virtual environment exists..."
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "❌ Failed to create virtual environment"
        exit 1
    fi
    echo "✅ Virtual environment created!"
else
    echo "✅ Virtual environment found!"
fi
echo ""

echo "🔌 Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "❌ Failed to activate virtual environment"
    exit 1
fi
echo "✅ Virtual environment activated!"
echo ""

echo "🔍 Checking if dependencies are installed..."
python -c "import cv2" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📦 Installing dependencies... (This may take a few minutes)"
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install dependencies"
        exit 1
    fi
    echo "✅ Dependencies installed!"
else
    echo "✅ Dependencies already installed!"
fi
echo ""

echo "🚀 Starting Invisible Cloak application..."
echo ""
echo "⚡ IMPORTANT: When prompted, STEP OUT OF THE FRAME for background capture!"
echo ""
sleep 3

python main.py

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Application exited with error"
    read -p "Press Enter to exit..."
fi

deactivate
