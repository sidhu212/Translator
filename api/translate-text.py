from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from googletrans import Translator
import json

app = FastAPI()

# Initialize translator
translator = Translator()

class TextRequest(BaseModel):
    text: str

class TranslationResponse(BaseModel):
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

@app.post("/translate-text")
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

# Vercel serverless function handler
def handler(request):
    return app(request.scope, request.receive, request.send)
