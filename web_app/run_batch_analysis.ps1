# APK Batch Analysis Tool - PowerShell Script
Write-Host "APK Batch Analysis Tool" -ForegroundColor Green
Write-Host "======================" -ForegroundColor Green

# Change to the script's directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

Write-Host "Current Directory: $scriptDir" -ForegroundColor Gray

# Set the directory containing APK files
$APK_DIR = "C:\Users\rueee\Desktop\1"

# Set output CSV file (in current directory)
$OUTPUT_FILE = "apk_analysis_results.csv"

Write-Host "APK Directory: $APK_DIR" -ForegroundColor Cyan
Write-Host "Output File: $OUTPUT_FILE" -ForegroundColor Cyan

# Check if APK directory exists
if (-not (Test-Path $APK_DIR)) {
    Write-Host "Error: APK directory does not exist!" -ForegroundColor Red
    Write-Host "Please check if the directory $APK_DIR exists." -ForegroundColor Yellow
    pause
    exit 1
}

# Check if Python is available
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Python not found"
    }
    Write-Host "Python version: $pythonVersion" -ForegroundColor Gray
} catch {
    Write-Host "Error: Python is not installed or not in PATH!" -ForegroundColor Red
    Write-Host "Please install Python and make sure to check 'Add Python to PATH' during installation." -ForegroundColor Yellow
    Write-Host "See PYTHON_INSTALLATION.md for detailed instructions." -ForegroundColor Yellow
    pause
    exit 1
}

# Check if batch_analyze.py exists
if (-not (Test-Path "batch_analyze.py")) {
    Write-Host "Error: batch_analyze.py not found in current directory!" -ForegroundColor Red
    pause
    exit 1
}

# Ask user how many files to analyze
$limit = Read-Host "How many APK files would you like to analyze? (Press Enter for all files)"

if ($limit -eq "") {
    Write-Host "Analyzing all APK files..." -ForegroundColor Yellow
    $command = "python batch_analyze.py `"$APK_DIR`" -o `"$OUTPUT_FILE`""
} else {
    Write-Host "Analyzing first $limit APK files..." -ForegroundColor Yellow
    $command = "python batch_analyze.py `"$APK_DIR`" -o `"$OUTPUT_FILE`" -n $limit"
}

Write-Host "Command: $command" -ForegroundColor Gray
Write-Host ""

# Run the batch analysis
try {
    Invoke-Expression $command
    if ($LASTEXITCODE -ne 0) {
        throw "Batch analysis failed with exit code $LASTEXITCODE"
    }
    Write-Host ""
    Write-Host "Analysis complete!" -ForegroundColor Green
    Write-Host "Results should be saved to: $OUTPUT_FILE" -ForegroundColor Cyan
} catch {
    Write-Host ""
    Write-Host "Error: Batch analysis failed!" -ForegroundColor Red
    Write-Host "Error details: $_" -ForegroundColor Yellow
    pause
    exit 1
}

$showResults = Read-Host "Would you like to view the results? (y/n)"

if ($showResults -eq "y" -or $showResults -eq "Y") {
    # Check if file exists and open it
    if (Test-Path $OUTPUT_FILE) {
        Write-Host "Opening results file..." -ForegroundColor Yellow
        Invoke-Item $OUTPUT_FILE
    } else {
        Write-Host "Warning: Results file not found!" -ForegroundColor Yellow
        Write-Host "This might be because:" -ForegroundColor Yellow
        Write-Host "1. No APK files were found in the directory" -ForegroundColor Yellow
        Write-Host "2. All analyses failed" -ForegroundColor Yellow
        Write-Host "3. The script completed but had an issue writing the file" -ForegroundColor Yellow
    }
}

Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")