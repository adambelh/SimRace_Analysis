#!/bin/bash
# GT7 Corner Module - Interactive Demo
# Run this to see lap comparison results with visualization

echo ""
echo "===================================="
echo "GT7 Corner Module - Interactive Demo"
echo "===================================="
echo ""
echo "Running lap comparison on sample data..."
echo "CSV Files: gt7_23-06-11-50.csv (reference)"
echo "           gt7_24-06-16-40.csv (comparison)"
echo ""

# Navigate to Project_GT7 if needed
if [ ! -f "pytest.ini" ]; then
    cd Project_GT7
fi

if [ ! -f "corner/main.py" ]; then
    echo "Error: corner/main.py not found."
    exit 1
fi

# Check if venv exists
if [ ! -f "../.venv/bin/python" ]; then
    echo "Installing virtual environment..."
    python -m venv ../.venv
fi

# Install dependencies
echo "Installing dependencies..."
../.venv/bin/python -m pip install -q -r requirements.txt

# Run the lap comparison demo
echo ""
../.venv/bin/python corner/main.py csvLogs/gt7_23-06-11-50.csv csvLogs/gt7_24-06-16-40.csv

echo ""
echo "✅ Demo complete! (Close matplotlib window to exit)"
echo ""
