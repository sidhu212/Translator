# Nepali & Sinhala → English Translator

A modern, responsive web application for translating Nepali and Sinhala text to English. Supports both direct text input and file upload (images/PDFs) with OCR text extraction.

## Features

- 🌐 **Direct Text Translation**: Paste or type Nepali/Sinhala text
- 📄 **File Upload Support**: Upload images (JPG, PNG) or PDF files
- 🔍 **OCR Text Extraction**: Automatically extract text from uploaded files
- 🎨 **Modern UI**: Clean, responsive design with Tailwind CSS
- 🌙 **Dark Mode**: Toggle between light and dark themes
- 📱 **Mobile Friendly**: Fully responsive design
- ⚡ **Real-time Processing**: Live loading states and progress messages
- 💾 **Download Results**: Save translations as text files

## Tech Stack

### Frontend
- React 18
- Tailwind CSS
- Lucide React (icons)
- Axios (HTTP client)

### Backend
- FastAPI
- Tesseract OCR
- Google Translate
- Pillow (image processing)
- pdf2image (PDF processing)

## Quick Start

### 1. Install Dependencies

**Frontend:**
```bash
npm install
```

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

### 2. Install Tesseract OCR

**Windows:**
- Download from https://github.com/UB-Mannheim/tesseract/wiki
- Install Nepali and Sinhala language packs

**macOS:**
```bash
brew install tesseract tesseract-lang
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-nep tesseract-ocr-sin
```

### 3. Run the Application

**Start the backend:**
```bash
cd backend
python main.py
```

**Start the frontend:**
```bash
npm start
```

The application will be available at `http://localhost:3000`

## Usage

1. **Text Translation**: Paste Nepali or Sinhala text in the text area and click "Translate Now"
2. **File Upload**: Drag and drop an image or PDF file, or click to choose a file
3. **View Results**: See both extracted text (if from file) and translated English text
4. **Download**: Save the translation as a text file

## API Endpoints

- `POST /translate-text` - Translate text directly
- `POST /upload` - Upload and process files
- `GET /health` - Health check

## Development

### Frontend Development
```bash
npm start          # Start development server
npm run build      # Build for production
npm test           # Run tests
```

### Backend Development
```bash
cd backend
python main.py     # Start development server
```

## Features in Detail

### Text Input
- Large textarea for pasting text
- Placeholder text in Nepali/Sinhala
- Real-time validation

### File Upload
- Drag & drop interface
- Support for images (JPG, PNG) and PDFs
- File type validation
- Visual feedback for uploads

### Translation Process
1. **Text Input**: Direct translation using Google Translate
2. **File Upload**: OCR extraction → Translation
3. **Loading States**: Progress messages and spinners
4. **Error Handling**: User-friendly error messages

### UI/UX
- Clean, modern design
- Smooth animations and transitions
- Responsive layout for all devices
- Dark/light mode toggle
- Flag icons for visual context

## Contributing

Built by Siddharth Singh

## License

MIT License
