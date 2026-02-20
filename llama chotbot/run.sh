#!/bin/bash
echo ""
echo "========================================"
echo "Llama Weather Chatbot - Web Version"
echo "========================================"
echo ""
echo "Installing dependencies..."
python3 -m pip install -r requirements.txt --upgrade -q
echo ""
echo "Starting Flask backend server..."
echo "Backend: http://127.0.0.1:5000"
echo ""
echo "Opening browser..."
sleep 2
open http://127.0.0.1:5000 2>/dev/null || xdg-open http://127.0.0.1:5000 2>/dev/null || echo "Open http://127.0.0.1:5000 in your browser"
python3 backend/main.py
