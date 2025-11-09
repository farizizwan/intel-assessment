#!/bin/bash

cd "$(dirname "$0")/../backend"

# Activate virtual environment
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    echo "Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Start backend server
echo "Starting Video Intelligence Backend..."
python main.py
