#!/bin/bash

# User Behavior Analytics Platform - Run Script

echo "=========================================="
echo "User Behavior Analytics Platform"
echo "=========================================="
echo ""

# Check if data exists
if [ ! -f "data/user_activity_data.csv" ]; then
    echo "Generating initial data..."
    python data_simulation.py
    echo ""
fi

echo "Starting Streamlit dashboard..."
echo "Dashboard will open at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

streamlit run app.py --server.port 8501 --server.address 0.0.0.0
