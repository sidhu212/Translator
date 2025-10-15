# Setup Guide - Nepali & Sinhala Translation App

## Prerequisites

### 1. Node.js and npm
- Download from https://nodejs.org/
- Version 16 or higher recommended

### 2. Python 3.8+
- Download from https://python.org/
- Make sure pip is installed

### 3. Tesseract OCR
**Windows:**
1. Download Tesseract from https://github.com/UB-Mannheim/tesseract/wiki
2. Install with Nepali and Sinhala language packs
3. Add Tesseract to your PATH

**macOS:**
```bash
brew install tesseract tesseract-lang
```

**Linux:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-nep tesseract-ocr-sin
```

## Quick Start

### Option 1: Automated Setup (Recommended)

**Start Backend:**
```bash
python start_backend.py
```

**Start Frontend:**
- **Windows:** Double-click `start_frontend.bat`
- **macOS/Linux:** `./start_frontend.sh`

### Option 2: Manual Setup

**1. Install Backend Dependencies:**
```bash
cd backend
pip install -r requirements.txt
```

**2. Start Backend Server:**
```bash
cd backend
python main.py
```

**3. Install Frontend Dependencies:**
```bash
npm install
```

**4. Start Frontend:**
```bash
npm start
```

## Verification

1. **Backend:** Visit http://localhost:8000 - should show API message
2. **Frontend:** Visit http://localhost:3000 - should show translation interface
3. **Test Translation:** Try pasting some text and clicking "Translate Now"

## Troubleshooting

### Common Issues

**1. Tesseract not found:**
- Make sure Tesseract is installed and in PATH
- On Windows, you may need to restart your terminal

**2. Python dependencies fail:**
- Try: `pip install --upgrade pip`
- Then: `pip install -r backend/requirements.txt`

**3. Frontend won't start:**
- Try: `npm install --force`
- Clear cache: `npm start -- --reset-cache`

**4. CORS errors:**
- Make sure backend is running on port 8000
- Check that CORS is enabled in backend/main.py

**5. OCR not working:**
- Verify Tesseract installation: `tesseract --version`
- Check language packs are installed
- Try with simple text first

### Port Conflicts

If ports 3000 or 8000 are in use:
- **Frontend:** Set `PORT=3001 npm start`
- **Backend:** Change port in `backend/main.py` and update frontend API URL

## Development

### Backend Development
```bash
cd backend
python main.py
```

### Frontend Development
```bash
npm start
```

### Building for Production
```bash
npm run build
```

## API Testing

Test the API directly:

**Text Translation:**
```bash
curl -X POST "http://localhost:8000/translate-text" \
     -H "Content-Type: application/json" \
     -d '{"text": "नमस्ते"}'
```

**File Upload:**
```bash
curl -X POST "http://localhost:8000/upload" \
     -F "file=@your_image.jpg"
```

## Support

If you encounter issues:
1. Check the console for error messages
2. Verify all dependencies are installed
3. Make sure Tesseract is working: `tesseract --version`
4. Test with simple text first before trying complex files

Built by Siddharth Singh
