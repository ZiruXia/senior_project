# Python Installation Guide for APK Analysis Tools

## Prerequisites
Before running the APK analysis tools, you need to install Python on your system.

## Installation Steps

### 1. Download Python
1. Go to https://www.python.org/downloads/
2. Download the latest Python 3.x version for Windows
3. Run the installer

### 2. Install Python
During installation, make sure to:
- Check "Add Python to PATH" (this is crucial!)
- Choose "Install for all users" if you have admin rights
- Click "Install Now"

### 3. Verify Installation
After installation, open Command Prompt and run:
```
python --version
```

You should see something like:
```
Python 3.x.x
```

### 4. Install Required Dependencies
Navigate to the web_app directory and install dependencies:
```
cd C:\Users\rueee\Desktop\Senior_project\clear\web_app
pip install -r requirements.txt
```

## Running the Tools

### Web Application
```
python app.py
```
Then open your browser to http://localhost:5000

### Batch Analysis
```
python batch_analyze.py "C:\Users\rueee\Desktop\1" -o results.csv
```

## Troubleshooting

If you get "python is not recognized" error:
1. Make sure you checked "Add Python to PATH" during installation
2. Restart your computer after installation
3. Try using `py` instead of `python` in commands

If you get permission errors:
1. Run Command Prompt as Administrator
2. Or install Python for all users