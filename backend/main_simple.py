from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from googletrans import Translator

app = FastAPI(title="Nepali & Sinhala Translation API", version="1.0.0")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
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
    """Upload and process file (simplified version without OCR)"""
    try:
        # For now, return a message that OCR is not available
        return UploadResponse(
            extracted_text="OCR functionality requires Tesseract installation. Please use text input for now.",
            translated_text="To use file upload, please install Tesseract OCR from https://github.com/UB-Mannheim/tesseract/wiki"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"File processing failed: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
