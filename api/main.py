from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pytesseract
from PIL import Image
import io
import tempfile
import os
from pdf2image import convert_from_bytes
from googletrans import Translator
import uvicorn

app = FastAPI(title="Nepali & Sinhala Translation API", version="1.0.0")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for Vercel deployment
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize translator
translator = Translator()

class TextRequest(BaseModel):
    text: str

class TranslationResponse(BaseModel):
    translated_text: str

class UploadResponse(BaseModel):
    extracted_text: str
    translated_text: str

def extract_text_from_image(image_bytes: bytes) -> str:
    """Extract text from image using OCR"""
    try:
        # Open image from bytes
        image = Image.open(io.BytesIO(image_bytes))
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Extract text using Tesseract OCR
        # Configure for Nepali and Sinhala languages
        custom_config = r'--oem 3 --psm 6 -l nep+sin'
        extracted_text = pytesseract.image_to_string(image, config=custom_config)
        
        return extracted_text.strip()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR processing failed: {str(e)}")

def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """Extract text from PDF using OCR"""
    try:
        # Convert PDF to images
        images = convert_from_bytes(pdf_bytes, dpi=300)
        
        extracted_texts = []
        for image in images:
            # Extract text from each page
            custom_config = r'--oem 3 --psm 6 -l nep+sin'
            text = pytesseract.image_to_string(image, config=custom_config)
            if text.strip():
                extracted_texts.append(text.strip())
        
        return '\n'.join(extracted_texts)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF processing failed: {str(e)}")

def translate_text(text: str) -> str:
    """Translate text from Nepali/Sinhala to English"""
    try:
        if not text.strip():
            return ""
        
        # Detect language and translate to English
        result = translator.translate(text, dest='en')
        return result.text
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Translation failed: {str(e)}")

@app.get("/")
async def root():
    return {"message": "Nepali & Sinhala Translation API is running!"}

@app.post("/translate-text", response_model=TranslationResponse)
async def translate_text_endpoint(request: TextRequest):
    """Translate text directly"""
    try:
        if not request.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        translated_text = translate_text(request.text)
        return TranslationResponse(translated_text=translated_text)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Translation failed: {str(e)}")

@app.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
    """Upload and process file (image or PDF)"""
    try:
        # Validate file type
        if not file.content_type.startswith('image/') and file.content_type != 'application/pdf':
            raise HTTPException(status_code=400, detail="Only images and PDF files are supported")
        
        # Read file content
        file_content = await file.read()
        
        # Extract text based on file type
        if file.content_type.startswith('image/'):
            extracted_text = extract_text_from_image(file_content)
        else:  # PDF
            extracted_text = extract_text_from_pdf(file_content)
        
        if not extracted_text.strip():
            raise HTTPException(status_code=400, detail="No text could be extracted from the file")
        
        # Translate the extracted text
        translated_text = translate_text(extracted_text)
        
        return UploadResponse(
            extracted_text=extracted_text,
            translated_text=translated_text
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"File processing failed: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Vercel serverless function handler
def handler(request):
    return app(request.scope, request.receive, request.send)
