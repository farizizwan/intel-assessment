#!/bin/bash

# Start Video Intelligence Backend Server
# This script starts the hybrid server which supports both REST and gRPC

cd "$(dirname "$0")"

echo "============================================================"
echo "Starting Video Intelligence Backend Server"
echo "============================================================"
echo ""
echo "Mode: Hybrid (REST + gRPC)"
echo "REST API will be available on: http://localhost:8000"
echo "gRPC Server will be available on: localhost:50051"
echo ""
echo "This may take 30-60 seconds on first run while loading AI models..."
echo ""

# Start the hybrid server
python3 hybrid_server.py

echo ""
echo "Server stopped."
