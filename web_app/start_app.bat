@echo off
echo APK Malware Detector - Startup Script
echo ======================================

echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo Python is installed
) else (
    echo Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b
)

echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Failed to install dependencies
    pause
    exit /b
)

echo Starting the application...
echo Open your browser and navigate to http://localhost:5000
python app.py