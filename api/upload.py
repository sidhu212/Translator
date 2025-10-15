from fastapi import FastAPI, File, UploadFile, HTTPException
from pydantic import BaseModel
import pytesseract
from PIL import Image
import io
from pdf2image import convert_from_bytes
from googletrans import Translator
import json

app = FastAPI()

# Initialize translator
translator = Translator()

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

@app.post("/upload")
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

# Vercel serverless function handler
def handler(request):
    return app(request.scope, request.receive, request.send)
