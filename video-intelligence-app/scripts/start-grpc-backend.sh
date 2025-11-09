#!/bin/bash

cd "$(dirname "$0")/../backend"

# Check if running in Docker
if [ -f "/.dockerenv" ]; then
    python grpc_server.py
    exit 0
fi

# Activate virtual environment
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    echo "Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Check if Envoy is installed
if ! command -v envoy &> /dev/null; then
    echo "Warning: Envoy proxy is not installed."
    echo "gRPC-Web requires Envoy to work with browsers."
    echo ""
    echo "To install Envoy:"
    echo "  macOS: brew install envoy"
    echo "  Docker: Use docker-compose up"
    echo ""
    echo "Starting gRPC server anyway (will work with gRPC clients but not browsers)..."
fi

# Start gRPC server
echo "Starting gRPC Video Intelligence Server..."
python grpc_server.py
