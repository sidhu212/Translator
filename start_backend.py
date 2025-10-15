#!/usr/bin/env python3
"""
Startup script for the Nepali & Sinhala Translation API
"""
import subprocess
import sys
import os

def check_tesseract():
    """Check if Tesseract is installed"""
    try:
        result = subprocess.run(['tesseract', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Tesseract OCR is installed")
            return True
    except FileNotFoundError:
        pass
    
    print("❌ Tesseract OCR is not installed")
    print("Please install Tesseract OCR:")
    print("  Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
    print("  macOS: brew install tesseract tesseract-lang")
    print("  Linux: sudo apt-get install tesseract-ocr tesseract-ocr-nep tesseract-ocr-sin")
    return False

def install_requirements():
    """Install Python requirements"""
    print("📦 Installing Python dependencies...")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'backend/requirements.txt'], 
                      check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def start_server():
    """Start the FastAPI server"""
    print("🚀 Starting translation API server...")
    os.chdir('backend')
    try:
        subprocess.run([sys.executable, 'main.py'], check=True)
    except KeyboardInterrupt:
        print("\n👋 Server stopped")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start server: {e}")

if __name__ == "__main__":
    print("🌐 Nepali & Sinhala Translation API")
    print("=" * 40)
    
    if not check_tesseract():
        sys.exit(1)
    
    if not install_requirements():
        sys.exit(1)
    
    start_server()
