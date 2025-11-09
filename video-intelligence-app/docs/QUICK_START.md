# Quick Start Guide

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.9+** ([Download](https://www.python.org/downloads/))
- **Node.js 16+** ([Download](https://nodejs.org/))
- **FFmpeg** ([Installation guide](https://ffmpeg.org/download.html))
- At least **8GB RAM** (16GB recommended)
- **5GB free disk space** (for models and storage)

### Installing FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

## Installation

### Option 1: Automated Setup (Recommended)

**Linux/macOS:**
```bash
cd video-intelligence-app
chmod +x scripts/setup.sh
./scripts/setup.sh
```

**Windows:**
```cmd
cd video-intelligence-app
scripts\setup.bat
```

### Option 2: Manual Setup

**Backend:**
```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate (Linux/macOS)
source venv/bin/activate
# OR Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create directories
mkdir -p storage/{videos,frames,artifacts}
```

**Frontend:**
```bash
cd frontend
npm install
```

## Running the Application

### Step 1: Start the Backend

**Linux/macOS:**
```bash
cd backend
source venv/bin/activate
python main.py
```

**Windows:**
```cmd
cd backend
venv\Scripts\activate
python main.py
```

The backend will start on **http://localhost:8000**

### Step 2: Start the Frontend

Open a new terminal:

```bash
cd frontend
npm run dev
```

The frontend will start on **http://localhost:3000**

### Step 3: Open the Application

Open your browser and navigate to:
```
http://localhost:3000
```

## First Use

1. **Upload a Video**
   - Drag and drop a video file or click to browse
   - Supported formats: MP4, MOV, AVI, MKV
   - Max file size: 100MB
   - Recommended: Videos under 5 minutes

2. **Wait for Processing**
   - Transcription (~10-30 seconds)
   - Vision analysis (~5-15 seconds)
   - You'll see results automatically in the chat

3. **Start Chatting**
   - Ask questions about the video
   - Request summaries or insights
   - Generate PDF or PowerPoint reports

## Example Queries

Try these sample questions:

- "Summarize this video"
- "What are the key points?"
- "What objects are visible in the video?"
- "Generate a PDF report"
- "Create a PowerPoint presentation"
- "What was said in the video?"

## Troubleshooting

### Backend won't start

**Error: ModuleNotFoundError**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

**Error: Port 8000 already in use**
```bash
# Kill the process using port 8000
# Linux/macOS
lsof -ti:8000 | xargs kill -9

# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Frontend won't start

**Error: Module not found**
```bash
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

**Error: Port 3000 already in use**
- Change port in `vite.config.js` or kill the process

### Video processing fails

**Whisper model download fails**
- The first run will download the Whisper model (~140MB)
- Ensure stable internet connection
- Model is cached for future use

**FFmpeg not found**
- Install FFmpeg and add to system PATH
- Restart terminal after installation

### Performance issues

- Close other applications to free RAM
- Use smaller video files (<2 minutes)
- Reduce video resolution before upload
- Ensure SSD storage for better I/O

## Next Steps

- Read [ARCHITECTURE.md](ARCHITECTURE.md) for system overview
- Check [API_REFERENCE.md](API_REFERENCE.md) for API details
- See [CONFIGURATION.md](CONFIGURATION.md) for customization options

## Support

For issues or questions:
1. Check existing documentation
2. Review error logs in terminal
3. Create an issue with:
   - Error message
   - Steps to reproduce
   - System information (OS, Python version, Node version)
