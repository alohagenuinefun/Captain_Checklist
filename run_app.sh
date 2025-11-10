#!/bin/bash
# Waymaker Marine - Digital Preflight Checklist Launcher

echo "Starting Waymaker Marine Digital Preflight Checklist..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null
then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.8 or higher from https://www.python.org/"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "Using Python version: $PYTHON_VERSION"

# Navigate to the script directory
cd "$(dirname "$0")"

# Run the application
python3 preflight_checklist.py

echo ""
echo "Application closed."
