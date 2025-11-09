#!/bin/bash

# Build executable for Video Intelligence Backend
# Creates a standalone executable with all dependencies bundled

set -e

echo "========================================="
echo "Video Intelligence Backend Builder"
echo "========================================="
echo ""

# Check if PyInstaller is installed
if ! python3 -c "import PyInstaller" 2>/dev/null; then
    echo "Installing PyInstaller..."
    pip install pyinstaller
fi

echo "Building executable with PyInstaller..."
echo ""

# Clean previous builds
rm -rf build dist *.spec

# Build executable
pyinstaller \
  --onefile \
  --name video-intelligence-backend \
  --add-data "proto:proto" \
  --add-data "agents:agents" \
  --add-data "storage:storage" \
  --hidden-import=grpc \
  --hidden-import=grpcio \
  --hidden-import=whisper \
  --hidden-import=cv2 \
  --hidden-import=fastapi \
  --hidden-import=uvicorn \
  --hidden-import=sqlalchemy \
  --hidden-import=fpdf2 \
  --hidden-import=pptx \
  --collect-all whisper \
  --collect-all transformers \
  --copy-metadata torch \
  --copy-metadata transformers \
  server.py

echo ""
echo "========================================="
echo "Build Complete!"
echo "========================================="
echo ""
echo "Executable location:"
echo "  → $(pwd)/dist/video-intelligence-backend"
echo ""
echo "File size:"
ls -lh dist/video-intelligence-backend | awk '{print "  → " $5}'
echo ""
echo "To run:"
echo "  ./dist/video-intelligence-backend"
echo ""
echo "Note: First run will download AI models (~500MB)"
echo "========================================="
