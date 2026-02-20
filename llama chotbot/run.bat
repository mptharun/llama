@echo off
title Llama Weather Chatbot - Web Version
echo.
echo ========================================
echo Llama Weather Chatbot for India
echo ========================================
echo.
echo WARNING: Python 3.5 Anaconda detected
echo Recommended: Upgrade to Python 3.8+
echo.
echo Attempting to fix pip...
python -m pip install --upgrade pip setuptools wheel 2>nul
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Your Python installation is broken.
    echo.
    echo SOLUTION 1 - Upgrade Python:
    echo 1. Download Python 3.10 from https://python.org
    echo 2. Choose "Add Python to PATH" during installation
    echo 3. Restart this batch file
    echo.
    echo SOLUTION 2 - Update Anaconda:
    echo 1. Open Anaconda Prompt
    echo 2. Run: conda install python=3.10
    echo 3. Restart this batch file
    echo.
    echo SOLUTION 3 - Manual Start:
    echo 1. Manually download Flask and requests
    echo 2. Or use: pip3 instead of pip
    echo.
    pause
    exit /b 1
)

echo Installing dependencies...
python -m pip install Flask requests -q

if %errorlevel% neq 0 (
    echo Failed. Try installing manually:
    echo.
    echo pip install Flask requests
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Starting Flask Backend...
echo ========================================
echo.
echo Backend: http://127.0.0.1:5000
echo Opening browser in 3 seconds...
echo.
timeout /t 3 /nobreak
start http://127.0.0.1:5000

python backend/main.py
pause
