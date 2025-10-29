# APK Malware Detector - Startup Script
Write-Host "APK Malware Detector - Startup Script" -ForegroundColor Green
Write-Host "======================================" -ForegroundColor Green

Write-Host "Checking Python installation..." -ForegroundColor Yellow
if (Get-Command python -ErrorAction SilentlyContinue) {
    $pythonVersion = python --version
    Write-Host "Python is installed: $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "Make sure to check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    pause
    exit
}

Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install dependencies" -ForegroundColor Red
    pause
    exit
}

Write-Host "Starting the application..." -ForegroundColor Yellow
Write-Host "Open your browser and navigate to http://localhost:5000" -ForegroundColor Cyan
python app.py