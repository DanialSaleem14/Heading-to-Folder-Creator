#!/usr/bin/env python3
"""
Setup script for the Document Sorter project
This script helps set up the environment and install dependencies
"""

import subprocess
import sys
import os

def install_requirements():
    """Install all required packages from requirements.txt"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def check_tesseract():
    """Check if Tesseract OCR is installed"""
    try:
        subprocess.run(["tesseract", "--version"], capture_output=True, check=True)
        print("✅ Tesseract OCR is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️ Tesseract OCR not found. Please install it for image text extraction:")
        print("   Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
        print("   macOS: brew install tesseract")
        print("   Linux: sudo apt-get install tesseract-ocr")
        return False

def create_directories():
    """Create necessary directories"""
    dirs = ["dokumente", "sortiert"]
    for dir_name in dirs:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
            print(f"✅ Created directory: {dir_name}")
        else:
            print(f"📁 Directory already exists: {dir_name}")

def main():
    print("🚀 Setting up Document Sorter...")
    print("=" * 50)
    
    # Install requirements
    if not install_requirements():
        print("❌ Setup failed. Please check the error messages above.")
        return False
    
    print()
    
    # Check Tesseract
    check_tesseract()
    
    print()
    
    # Create directories
    create_directories()
    
    print()
    print("✅ Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Add your documents to the 'dokumente' folder")
    print("2. Run: python document_sorter.py")
    print("3. Check the 'sortiert' folder for organized documents")
    
    return True

if __name__ == "__main__":
    main()
