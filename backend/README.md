# Nepali & Sinhala Translation API

A FastAPI backend service for translating Nepali and Sinhala text to English using OCR and Google Translate.

## Features

- Direct text translation
- OCR text extraction from images (JPG, PNG, etc.)
- OCR text extraction from PDF files
- Automatic language detection
- Translation from Nepali/Sinhala to English

## Setup

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Install Tesseract OCR:
   - **Windows**: Download from https://github.com/UB-Mannheim/tesseract/wiki
   - **macOS**: `brew install tesseract`
   - **Linux**: `sudo apt-get install tesseract-ocr`

3. Install additional language packs for Tesseract:
   - **Windows**: Download nep.traineddata and sin.traineddata from https://github.com/tesseract-ocr/tessdata
   - **macOS**: `brew install tesseract-lang`
   - **Linux**: `sudo apt-get install tesseract-ocr-nep tesseract-ocr-sin`

4. Run the server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

### POST /translate-text
Translate text directly.

**Request:**
```json
{
  "text": "नमस्ते"
}
```

**Response:**
```json
{
  "translated_text": "Hello"
}
```

### POST /upload
Upload and process a file (image or PDF).

**Request:** Multipart form data with file

**Response:**
```json
{
  "extracted_text": "Original text from file",
  "translated_text": "Translated English text"
}
```

### GET /health
Health check endpoint.

## Notes

- The API uses Google Translate for translation
- OCR processing supports Nepali and Sinhala languages
- PDF files are converted to images before OCR processing
- Large files may take longer to process
