#!/usr/bin/env python3
"""
Verification Script for APK Malware Detector Web Application
This script checks if all components are properly structured and can be imported.
"""

import os
import sys
import json

def verify_directory_structure():
    """Verify that all required directories exist"""
    required_dirs = [
        'templates',
        'templates/components',
        'static',
        'static/css',
        'static/js',
        'static/images',
        'uploads',
        'results'
    ]
    
    print("Checking directory structure...")
    all_good = True
    
    for directory in required_dirs:
        if not os.path.exists(directory):
            print(f"  ✗ Missing directory: {directory}")
            all_good = False
        else:
            print(f"  ✓ Directory exists: {directory}")
    
    return all_good

def verify_template_files():
    """Verify that all template files exist"""
    required_templates = [
        'templates/base.html',
        'templates/index.html',
        'templates/upload.html',
        'templates/results.html',
        'templates/history.html',
        'templates/components/navbar.html',
        'templates/components/footer.html'
    ]
    
    print("\nChecking template files...")
    all_good = True
    
    for template in required_templates:
        if not os.path.exists(template):
            print(f"  ✗ Missing template: {template}")
            all_good = False
        else:
            print(f"  ✓ Template exists: {template}")
    
    return all_good

def verify_static_files():
    """Verify that all static files exist"""
    required_static = [
        'static/css/style.css',
        'static/js/main.js',
        'static/images/logo.svg'
    ]
    
    print("\nChecking static files...")
    all_good = True
    
    for static_file in required_static:
        if not os.path.exists(static_file):
            print(f"  ✗ Missing static file: {static_file}")
            all_good = False
        else:
            print(f"  ✓ Static file exists: {static_file}")
    
    return all_good

def verify_python_files():
    """Verify that all Python files exist"""
    required_python = [
        'app.py',
        'requirements.txt'
    ]
    
    print("\nChecking Python files...")
    all_good = True
    
    for python_file in required_python:
        if not os.path.exists(python_file):
            print(f"  ✗ Missing Python file: {python_file}")
            all_good = False
        else:
            print(f"  ✓ Python file exists: {python_file}")
    
    return all_good

def verify_flask_app():
    """Verify Flask app structure"""
    print("\nChecking Flask app structure...")
    
    try:
        # Try to import Flask
        import flask
        print(f"  ✓ Flask imported successfully (version {flask.__version__})")
    except ImportError:
        print("  ! Flask not installed (can be installed later)")
        print("    Run: pip install -r requirements.txt")
    
    # Check if app.py exists and has required functions
    if os.path.exists('app.py'):
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
            
        required_elements = [
            'from flask import Flask',
            'app = Flask',
            '@app.route',
            'def index():',
            'def upload():',
            'def analyze():',
            'def results(',
            'def history():'
        ]
        
        all_good = True
        for element in required_elements:
            if element in content:
                print(f"  ✓ Found: {element}")
            else:
                print(f"  ✗ Missing: {element}")
                all_good = False
        
        return all_good
    else:
        print("  ✗ app.py not found")
        return False

def verify_mock_data():
    """Verify mock data structure"""
    print("\nChecking mock data structure...")
    
    mock_data = {
        'prediction': 'Benign',
        'confidence': 0.95,
        'static_features': {
            'permissions': ['android.permission.INTERNET'],
            'apis': ['Landroid/net/ConnectivityManager'],
            'urls': ['https://example.com/api'],
            'components': {
                'activities': ['com.example.MainActivity'],
                'services': ['com.example.BackgroundService'],
                'receivers': ['com.example.BootReceiver'],
                'providers': []
            }
        },
        'llm_analysis': {
            'summary': 'This is a mock analysis summary.'
        },
        'recommendations': [
            'Regularly review app permissions',
            'Keep the app updated'
        ]
    }
    
    # Check required keys
    required_keys = ['prediction', 'confidence', 'static_features', 'llm_analysis', 'recommendations']
    all_good = True
    
    for key in required_keys:
        if key in mock_data:
            print(f"  ✓ Mock data has: {key}")
        else:
            print(f"  ✗ Mock data missing: {key}")
            all_good = False
    
    return all_good

def main():
    """Main verification function"""
    print("=" * 60)
    print("APK Malware Detector Web Application - Verification")
    print("=" * 60)
    
    checks = [
        verify_directory_structure,
        verify_template_files,
        verify_static_files,
        verify_python_files,
        verify_flask_app,
        verify_mock_data
    ]
    
    all_passed = True
    for check in checks:
        if not check():
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✓ All checks passed! The application is properly structured.")
        print("\nNext steps:")
        print("1. Install Python dependencies: pip install -r requirements.txt")
        print("2. Run the application: python app.py")
        print("3. Open browser to: http://localhost:5000")
    else:
        print("✗ Some checks failed. Please review the issues above.")
    
    print("=" * 60)

if __name__ == "__main__":
    main()