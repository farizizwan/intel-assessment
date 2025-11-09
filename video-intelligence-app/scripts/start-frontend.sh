#!/bin/bash

cd "$(dirname "$0")/../frontend"

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "node_modules not found. Please run setup.sh first."
    exit 1
fi

# Start frontend dev server
echo "Starting Video Intelligence Frontend..."
npm run dev
