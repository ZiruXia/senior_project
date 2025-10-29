# Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment tool (optional but recommended)

## Quick Start

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd web_app
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python app.py
   ```

5. Open your browser and navigate to `http://localhost:5000`

## Detailed Installation

### Windows

1. Download and install Python from [python.org](https://www.python.org/downloads/)
2. Open Command Prompt as Administrator
3. Follow the quick start steps above

### macOS

1. Install Python using Homebrew:
   ```bash
   brew install python
   ```
2. Follow the quick start steps above

### Linux (Ubuntu/Debian)

1. Install Python and pip:
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv
   ```
2. Follow the quick start steps above

## Configuration

The application uses the following environment variables:

- `FLASK_ENV`: Set to `development` or `production`
- `SECRET_KEY`: Secret key for Flask sessions
- `PORT`: Port number (defaults to 5000)

## Troubleshooting

### Common Issues

1. **Permission denied when running scripts**:
   ```bash
   chmod +x run.py
   ```

2. **Module not found errors**:
   Make sure you've activated your virtual environment and installed all dependencies.

3. **Port already in use**:
   Change the port in `run.py` or set the `PORT` environment variable.

### Getting Help

If you encounter any issues not covered here, please:
1. Check the Flask documentation
2. Search for similar issues on Stack Overflow
3. Open an issue on the project repository