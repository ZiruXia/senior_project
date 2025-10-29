@echo off
echo APK Batch Analysis Tool
echo ======================

REM Change to the script's directory
cd /d %~dp0

REM Set the directory containing APK files
set APK_DIR=C:\Users\rueee\Desktop\1

REM Set output CSV file
set OUTPUT_FILE=apk_analysis_results.csv

echo APK Directory: %APK_DIR%
echo Output File: %OUTPUT_FILE%
echo Current Directory: %CD%
echo.

REM Check if APK directory exists
if not exist "%APK_DIR%" (
    echo Error: APK directory does not exist!
    echo Please check if the directory %APK_DIR% exists.
    pause
    exit /b 1
)

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH!
    echo Please install Python and make sure to check "Add Python to PATH" during installation.
    echo See PYTHON_INSTALLATION.md for detailed instructions.
    pause
    exit /b 1
)

REM Check if batch_analyze.py exists
if not exist "batch_analyze.py" (
    echo Error: batch_analyze.py not found in current directory!
    pause
    exit /b 1
)

REM Run the batch analysis
echo Starting batch analysis...
echo Command: python batch_analyze.py "%APK_DIR%" -o "%OUTPUT_FILE%"
echo.
python batch_analyze.py "%APK_DIR%" -o "%OUTPUT_FILE%"

if errorlevel 1 (
    echo.
    echo Error: Batch analysis failed!
    echo Please check the error message above.
    pause
    exit /b 1
)

echo.
echo Analysis complete!
echo Results should be saved to: %OUTPUT_FILE%
echo.

REM Check if file exists and open it
if exist "%OUTPUT_FILE%" (
    echo Press any key to view results...
    pause >nul
    start "" "%OUTPUT_FILE%"
) else (
    echo Warning: Results file not found!
    echo This might be because:
    echo 1. No APK files were found in the directory
    echo 2. All analyses failed
    echo 3. The script completed but had an issue writing the file
    echo.
    echo Please check the output above for any error messages.
    pause
)