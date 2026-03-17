#!/bin/bash

# Linux/macOS startup script for Association AI Intelligence Engine

set -e

echo "============================================"
echo "Association AI Intelligence Engine"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt

# Initialize project
echo "Initializing project..."
python init_project.py

# Start the API
echo ""
echo "Starting Association AI Intelligence Engine API..."
echo "API will be available at: http://localhost:8000"
echo "Documentation available at: http://localhost:8000/docs"
echo ""

python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
