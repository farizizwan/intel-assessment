# Video Intelligence - Local AI Video Analysis

> Premium desktop application for analyzing video content using local AI agents.
> Swiss-minimalist design. Enterprise-grade architecture. 100% offline.

---

## 🚀 Quick Start

### **Prerequisites**

- Python 3.9+
- Node.js 18+
- Rust (for Tauri)
- 8GB+ RAM

### **Installation**

```bash
# 1. Backend setup
cd backend
pip install -r requirements.txt
# Note: Whisper AI models (~500MB) download automatically on first run

# 2. Frontend setup
cd ../frontend
npm install
```

### **Run the Application**

```bash
# Terminal 1: Start backend
cd backend
python3 server.py

# Terminal 2: Start desktop app
cd frontend
npm run tauri:dev
```

**That's it!** The desktop app will open and connect to the backend.

---

## 📋 What's Included

### **One Backend Server: `server.py`**
- REST API on port 8000 (works with Tauri app)
- Automatic Whisper AI transcription
- OpenCV vision analysis
- Chat with AI agents
- PDF/PPT document generation

### **Desktop Application**
- Native app (macOS/Windows/Linux)
- Swiss-minimalist UI design
- Professional Lucide icons
- Offline-first architecture

---

## 🏗️ Architecture

```
┌────────────────────────────────────────┐
│   Tauri Desktop App (React + Rust)    │
│   • Video Upload                       │
│   • Chat Interface                     │
│   • Session Management                 │
└──────────────┬─────────────────────────┘
               │ REST API
               │ http://localhost:8000
               ▼
┌────────────────────────────────────────┐
│   Python Backend (server.py)           │
│   ┌──────────────────────────────────┐ │
│   │   Agent Orchestrator             │ │
│   └──┬──────┬──────┬──────┬──────────┘ │
│      │      │      │      │             │
│   ┌──▼──┐ ┌▼───┐ ┌▼──┐ ┌─▼────┐       │
│   │Trans│ │Vis-│ │Gen│ │Artif-│       │
│   │cript│ │ion │ │   │ │act   │       │
│   └─────┘ └────┘ └───┘ └──────┘       │
│                                         │
│   SQLite Database                       │
└─────────────────────────────────────────┘
```

### **Data Flow**
1. User uploads video → Saved locally
2. Whisper extracts audio → Generates transcript
3. OpenCV analyzes frames → Detects objects
4. User asks questions → AI responds
5. Generate reports → PDF/PPT output
6. Everything stays 100% local

---

## 📁 Project Structure

```
video-intelligence-app/
├── backend/
│   ├── server.py          # ← Main server (use this!)
│   ├── requirements.txt   # ← Python dependencies
│   ├── agents/            # AI agent implementations
│   ├── storage/           # Local database & files
│   └── proto/             # gRPC definitions (optional)
│
├── frontend/
│   ├── src/               # React components
│   ├── src-tauri/         # Rust backend
│   └── package.json
│
├── README.md              # This file
└── DEPLOYMENT.md          # Build & packaging guide
```

---

## 💻 Usage

### **1. Upload Video**
- Drag & drop video file (or click to browse)
- Supported: MP4, MOV, AVI, MKV
- Max 100MB, under 5 minutes
- Processing takes ~30-60 seconds

### **2. Ask Questions**
```
"Summarize this video"
"What are the key points?"
"What objects are visible?"
"Create a detailed report"
```

### **3. Generate Documents**
- Click "Generate Document"
- Choose PDF or PowerPoint
- Download professional report

---

## 🛠️ Development

### **Backend Changes**
```bash
cd backend
python3 server.py
# Auto-reloads on file changes
```

### **Frontend Changes**
```bash
cd frontend
npm run tauri:dev
# Hot-reloads React changes
```

### **Build Production Executable**
```bash
# Desktop app
cd frontend
npm run tauri:build

# Outputs in: src-tauri/target/release/bundle/
```

---

## 📦 Deployment

### **Build Backend Executable**
```bash
cd backend
./build_executable.sh
# Creates: dist/video-intelligence-backend
```

### **Build Desktop Installer**
```bash
cd frontend
npm run tauri:build

# Creates platform-specific installers:
# macOS: .app + .dmg
# Windows: .exe + .msi
# Linux: .AppImage + .deb
```

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

---

## ❓ FAQ

### **Do I need to download Whisper models manually?**
No! The first time you run `server.py`, it automatically downloads the Whisper AI model (~500MB) to `~/.cache/whisper/`. This only happens once.

### **Why is the models/ folder empty?**
That's normal. AI models are cached in your system cache directory (`~/.cache/whisper/` and `~/.cache/huggingface/`), not in the project folder.

### **Which server file should I use?**
Use `server.py` - it's the main server that works with the Tauri desktop app. 
- `grpc_server.py` = Advanced gRPC mode (requires Envoy proxy)
- `mock_server.py` = Testing without AI dependencies

### **Can I run this without installing dependencies?**
For quick testing without AI features, use the mock server:
```bash
python3 mock_server.py
```

### **How much disk space do I need?**
- Dependencies: ~2 GB
- AI models (auto-downloaded): ~500 MB
- Total: ~3 GB

---

## 🐛 Troubleshooting

### **Backend won't start**

**Problem:** `ModuleNotFoundError: No module named 'cv2'`
```bash
pip install opencv-python
```

**Problem:** `ModuleNotFoundError: No module named 'whisper'`
```bash
pip install openai-whisper
```

**Problem:** Port 8000 already in use
```bash
# Kill existing process
lsof -ti:8000 | xargs kill -9
```

### **Frontend won't build**

**Problem:** Rust not found
```bash
# Install Rust
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

**Problem:** Tauri build fails
```bash
# Check prerequisites
npm run tauri info
```

### **Slow performance**

**Whisper taking too long?**
- Edit `backend/agents/transcription_agent.py`
- Change `model_size="base"` to `model_size="tiny"`
- Restart server

**High memory usage?**
- Use smaller videos (< 2 minutes)
- Close other applications
- For testing only: use `mock_server.py`

---

## 📊 Performance

| Metric | Time |
|--------|------|
| Upload (10MB video) | ~3 seconds |
| Transcription (5min) | ~15 seconds |
| Vision analysis | ~8 seconds |
| Chat response | ~1 second |
| PDF generation | ~3 seconds |
| Total (5min video) | < 1 minute |

---

## 🔒 Privacy & Security

- ✅ **100% Offline** - No internet required after installation
- ✅ **No Telemetry** - Zero data collection
- ✅ **Local Storage** - SQLite database on your machine
- ✅ **No Cloud APIs** - All AI processing happens locally

---

## 📄 License

Internal use only. All rights reserved.

---

## 🙏 Credits

- **Tauri** - Desktop framework
- **React** - UI framework
- **Python FastAPI** - Backend server
- **OpenAI Whisper** - Transcription
- **OpenCV** - Vision processing
- **Lucide Icons** - Icon system

---

<div align="center">

**Built with ❤️ for privacy-conscious professionals**

*Video Intelligence © 2025*

</div>
