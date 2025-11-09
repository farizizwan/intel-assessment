@echo off
echo 🧠 Video Intelligence App - Setup Script
echo ==========================================

REM Check Python
echo Checking Python version...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python 3 is required but not installed.
    exit /b 1
)

REM Check Node.js
echo Checking Node.js version...
node --version >nul 2>&1
if errorlevel 1 (
    echo Node.js is required but not installed.
    exit /b 1
)

REM Backend setup
echo.
echo Setting up backend...
cd backend

REM Create virtual environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
pip install --upgrade pip
pip install -r requirements.txt

REM Create storage directories
echo Creating storage directories...
if not exist "storage\videos" mkdir storage\videos
if not exist "storage\frames" mkdir storage\frames
if not exist "storage\artifacts" mkdir storage\artifacts

echo Backend setup complete!

REM Frontend setup
cd ..\frontend
echo.
echo Setting up frontend...
echo Installing Node.js dependencies...
call npm install

echo.
echo ==========================================
echo ✅ Setup complete!
echo.
echo To start the application:
echo 1. Start backend:  cd backend ^&^& venv\Scripts\activate ^&^& python main.py
echo 2. Start frontend: cd frontend ^&^& npm run dev
echo.
echo Then open http://localhost:3000 in your browser

pause
