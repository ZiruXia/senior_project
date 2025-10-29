"""
Test script to verify the web application structure
"""

import os
import sys

def check_structure():
    """Check if all required files and directories exist"""
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        'templates/base.html',
        'templates/index.html',
        'templates/upload.html',
        'templates/results.html',
        'templates/history.html',
        'templates/components/navbar.html',
        'templates/components/footer.html',
        'static/css/style.css',
        'static/js/main.js',
        'static/images/logo.svg'
    ]
    
    missing_files = []
    for file_path in required_files:
        full_path = os.path.join(os.getcwd(), file_path)
        if not os.path.exists(full_path):
            missing_files.append(file_path)
    
    if missing_files:
        print("Missing files:")
        for file_path in missing_files:
            print(f"  - {file_path}")
        return False
    else:
        print("All required files are present.")
        return True

def check_imports():
    """Check if required modules can be imported"""
    required_modules = ['flask', 'sqlite3', 'json', 'uuid', 'datetime', 'os']
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            missing_modules.append(module)
    
    if missing_modules:
        print("Missing modules:")
        for module in missing_modules:
            print(f"  - {module}")
        return False
    else:
        print("All required modules are available.")
        return True

if __name__ == "__main__":
    print("Checking web application structure...")
    print("=" * 40)
    
    structure_ok = check_structure()
    print()
    
    print("Checking Python modules...")
    print("=" * 40)
    
    imports_ok = check_imports()
    print()
    
    if structure_ok and imports_ok:
        print("✓ Web application structure is correct and ready to run!")
        print("Once Python and Flask are properly installed, you can start the application with:")
        print("  python app.py")
    else:
        print("✗ There are issues with the application structure or environment.")
        print("Please check the missing files or modules listed above.")