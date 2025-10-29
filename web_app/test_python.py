#!/usr/bin/env python3
"""
Python Environment Test Script
"""

import sys
import os

def test_python():
    print("Python Environment Test")
    print("======================")
    
    # Test Python version
    print(f"Python version: {sys.version}")
    
    # Test current directory
    current_dir = os.getcwd()
    print(f"Current directory: {current_dir}")
    
    # Test if required modules can be imported
    required_modules = ['os', 'csv', 'argparse', 'datetime']
    print("\nTesting required modules:")
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"  ✓ {module}")
        except ImportError as e:
            print(f"  ✗ {module} - Error: {e}")
    
    # Test if batch_analyze.py exists
    if os.path.exists('batch_analyze.py'):
        print("  ✓ batch_analyze.py exists")
    else:
        print("  ✗ batch_analyze.py not found")
    
    # Test if APK directory exists
    apk_dir = r'C:\Users\rueee\Desktop\1'
    if os.path.exists(apk_dir):
        apk_files = [f for f in os.listdir(apk_dir) if f.endswith('.apk')]
        print(f"  ✓ APK directory exists with {len(apk_files)} APK files")
    else:
        print(f"  ✗ APK directory not found: {apk_dir}")

if __name__ == '__main__':
    test_python()