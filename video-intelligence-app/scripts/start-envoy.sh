#!/bin/bash

cd "$(dirname "$0")/../backend"

# Check if Envoy is installed
if ! command -v envoy &> /dev/null; then
    echo "Error: Envoy proxy is not installed."
    echo ""
    echo "Please install Envoy:"
    echo "  macOS:  brew install envoy"
    echo "  Ubuntu: sudo apt install getenvoy-envoy"
    echo "  Docker: docker-compose up envoy"
    echo ""
    exit 1
fi

# Start Envoy proxy
echo "Starting Envoy proxy for gRPC-Web..."
echo "Envoy will listen on:"
echo "  - HTTP/gRPC-Web: http://localhost:8080"
echo "  - Admin: http://localhost:9901"
echo ""
envoy -c envoy.yaml
