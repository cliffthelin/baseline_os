#!/bin/bash
# run_local.sh - wrapper to run Baseline OS locally with correct environment

# Get the project root directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Activate the virtual environment
if [ -f "$PROJECT_DIR/.venv/bin/activate" ]; then
    source "$PROJECT_DIR/.venv/bin/activate"
else
    echo "Error: Virtual environment not found at .venv"
    exit 1
fi

# Set PYTHONPATH to include src directory
export PYTHONPATH="$PROJECT_DIR/src"

# Run the application
echo "Starting Baseline OS (Local Mode)..."
python3 "$PROJECT_DIR/src/baseline.py"
