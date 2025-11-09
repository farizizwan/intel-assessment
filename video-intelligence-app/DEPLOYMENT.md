# Deployment Guide - Video Intelligence

Complete guide for building production-ready executables and deploying the Video Intelligence application.

---

## 📦 Quick Deployment

### **One-Command Build**

```bash
# Build everything (frontend + backend)
./scripts/build_all.sh

# Outputs:
# - Frontend: frontend/src-tauri/target/release/bundle/
# - Backend: backend/dist/video-intelligence-backend
```

---

## 🖥️ Frontend (Tauri Desktop App)

### **Build Native Executable**

```bash
cd frontend
npm run tauri:build
```

### **Outputs by Platform**

**macOS:**
```
src-tauri/target/release/bundle/macos/Video Intelligence.app
src-tauri/target/release/bundle/dmg/Video Intelligence_1.0.0_aarch64.dmg
```

**Windows:**
```
src-tauri\target\release\bundle\msi\Video Intelligence_1.0.0_x64_en-US.msi
src-tauri\target\release\Video Intelligence.exe
```

**Linux:**
```
src-tauri/target/release/bundle/appimage/video-intelligence_1.0.0_amd64.AppImage
src-tauri/target/release/bundle/deb/video-intelligence_1.0.0_amd64.deb
```

### **Installation**

**macOS:**
- Double-click `.dmg` file
- Drag to Applications folder

**Windows:**
- Run `.msi` installer
- Follow wizard

**Linux:**
- Make AppImage executable: `chmod +x *.AppImage`
- Run: `./video-intelligence_*.AppImage`
- Or install .deb: `sudo dpkg -i *.deb`

---

## 🐍 Backend (Python Server)

### **Method 1: PyInstaller (Standalone Executable)**

```bash
cd backend

# Run build script
./build_executable.sh

# Or manually:
pip install pyinstaller
pyinstaller \
  --onefile \
  --name video-intelligence-backend \
  --add-data "proto:proto" \
  --add-data "agents:agents" \
  --add-data "storage:storage" \
  --hidden-import=grpc \
  --hidden-import=whisper \
  --hidden-import=cv2 \
  --collect-all whisper \
  --collect-all transformers \
  server.py
```

**Output:** `backend/dist/video-intelligence-backend`

**Run:**
```bash
./dist/video-intelligence-backend
```

### **Method 2: Python Script (with venv)**

```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
python3 server.py
```

### **Method 3: Docker Container**

```bash
# Build Docker image
docker build -t video-intelligence-backend backend/

# Run container
docker run -p 8000:8000 video-intelligence-backend
```

---

## 🚀 Distribution

### **Complete Package**

Create a distributable package with both frontend and backend:

```
video-intelligence-v1.0.0/
├── Video Intelligence.app        # macOS desktop app
├── video-intelligence-backend    # Backend executable
├── README.txt                     # Quick start guide
└── LICENSE.txt
```

### **User Instructions**

1. **Extract the package**
2. **Run backend:**
   ```bash
   # macOS/Linux
   ./video-intelligence-backend

   # Windows
   video-intelligence-backend.exe
   ```
3. **Run desktop app:**
   - macOS: Double-click `Video Intelligence.app`
   - Windows: Double-click `Video Intelligence.exe`
   - Linux: `./video-intelligence.AppImage`

---

## 📊 Build Sizes

| Component | Size | Notes |
|-----------|------|-------|
| Frontend (macOS) | ~15 MB | Tauri + React bundle |
| Frontend (Windows) | ~18 MB | Including WebView2 |
| Frontend (Linux) | ~20 MB | Including dependencies |
| Backend (PyInstaller) | ~150 MB | With bundled Python |
| Backend (Script) | ~5 MB | Requires Python installed |
| AI Models (first run) | ~500 MB | Downloaded automatically |

---

## ⚡ Optimization

### **Reduce Backend Size**

```bash
# Use minimal requirements
pip install -r requirements-minimal.txt

# Or use mock server (no AI)
pyinstaller --onefile mock_server.py
```

### **Reduce Frontend Size**

```javascript
// vite.config.js
export default {
  build: {
    rollupOptions: {
      output: {
        manualChunks: undefined
      }
    },
    minify: 'esbuild',
    target: 'es2015'
  }
}
```

### **Code Splitting**

```javascript
// Lazy load components
const ChatInterface = lazy(() => import('./components/ChatInterface'))
```

---

## 🔒 Security

### **Code Signing**

**macOS:**
```bash
# Sign the app
codesign --sign "Developer ID Application: Your Name" \
  --deep \
  --force \
  "Video Intelligence.app"

# Notarize for macOS 10.14+
xcrun notarytool submit Video\ Intelligence.app.zip \
  --apple-id your@email.com \
  --password app-specific-password \
  --team-id TEAM_ID
```

**Windows:**
```powershell
# Sign with certificate
signtool sign /f certificate.pfx /p password Video\ Intelligence.exe
```

### **Checksum Verification**

```bash
# Generate checksums
shasum -a 256 Video\ Intelligence.app > checksums.txt
shasum -a 256 video-intelligence-backend >> checksums.txt

# Users verify
shasum -c checksums.txt
```

---

## 🌐 Auto-Updates (Future)

### **Tauri Updater**

```json
// tauri.conf.json
{
  "updater": {
    "active": true,
    "endpoints": [
      "https://releases.example.com/{{target}}/{{current_version}}"
    ],
    "dialog": true,
    "pubkey": "YOUR_PUBLIC_KEY"
  }
}
```

---

## 📝 Release Checklist

- [ ] Update version in `package.json`
- [ ] Update version in `Cargo.toml`
- [ ] Update CHANGELOG
- [ ] Run all tests
- [ ] Build for all platforms
- [ ] Test executables on clean machines
- [ ] Generate checksums
- [ ] Code sign (if applicable)
- [ ] Create release notes
- [ ] Tag release in git
- [ ] Upload to distribution server

---

## 🐛 Troubleshooting

### **PyInstaller Issues**

**Problem:** Import errors in executable
```bash
# Add to build script
--hidden-import=module_name
```

**Problem:** Large executable size
```bash
# Exclude unnecessary modules
--exclude-module=tkinter
--exclude-module=matplotlib
```

**Problem:** Runtime errors
```bash
# Run with console to see errors
pyinstaller --console server.py
```

### **Tauri Build Issues**

**Problem:** Build fails on macOS
```bash
# Update Xcode command line tools
xcode-select --install
```

**Problem:** Build fails on Windows
```bash
# Install Visual Studio Build Tools
# Install WebView2 Runtime
```

**Problem:** Large bundle size
```bash
# Optimize in tauri.conf.json
"bundle": {
  "resources": [],  // Remove unused resources
  "externalBin": []
}
```

---

## 📞 Support

For deployment issues:
1. Check build logs in `target/` or `dist/`
2. Verify all dependencies are installed
3. Test on target platform before distribution
4. Check [Tauri documentation](https://tauri.app)
5. Check [PyInstaller documentation](https://pyinstaller.org)

---

**Last Updated:** November 8, 2025
**Version:** 1.0.0
