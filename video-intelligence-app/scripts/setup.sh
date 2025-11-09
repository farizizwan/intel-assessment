#!/bin/bash

echo "🧠 Video Intelligence App - Setup Script"
echo "=========================================="

# Check Python version
echo "Checking Python version..."
python3 --version || { echo "Python 3 is required but not installed."; exit 1; }

# Check Node.js version
echo "Checking Node.js version..."
node --version || { echo "Node.js is required but not installed."; exit 1; }

# Check FFmpeg
echo "Checking FFmpeg..."
ffmpeg -version > /dev/null 2>&1 || echo "Warning: FFmpeg not found. Video processing may not work properly."

# Backend setup
echo ""
echo "Setting up backend..."
cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create storage directories
echo "Creating storage directories..."
mkdir -p storage/videos
mkdir -p storage/frames
mkdir -p storage/artifacts

echo "Backend setup complete!"

# Frontend setup
cd ../frontend
echo ""
echo "Setting up frontend..."
echo "Installing Node.js dependencies..."
npm install

echo ""
echo "=========================================="
echo "✅ Setup complete!"
echo ""
echo "To start the application:"
echo "1. Start backend:  cd backend && source venv/bin/activate && python main.py"
echo "2. Start frontend: cd frontend && npm run dev"
echo ""
echo "Then open http://localhost:3000 in your browser"
